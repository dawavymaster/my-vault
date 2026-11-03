--!strict
--[[
	DropperService (ServerScriptService.Services)
	The game loop. For every owned plot it:
	  1. drops balls on a timer (value fixed by the server at spawn),
	  2. tracks each ball's arrival time at the collect zone (no physics parts on the server),
	  3. hands each ball (an OrePool ore) at the belt end to the Combiner Forge (ForgeService) if the
	     plot owns it, else straight to the Splitter (SplitterService), which pays Currency (Path A)
	     or Research Data (Path B) through the reward sink wired in Init,
	  4. tells clients about new balls so they can draw them (BallsSpawned, batched),
	  5. applies Overclock speed / Overheat halt from HeatService to the drop timer,
	and it handles validated upgrade purchases (BuyUpgrade). Factory flow: README §8.

	Why balls are "logical" on the server: LihFolk "Tycoon Plots and Droppers End to End" §1 and §7
	(the "dropper trap": hundreds of physical server parts per server). The server owns value and
	timing; clients draw pooled parts that follow the same timeline (BallController).

	Standards: System/Security-Standards (type-check every remote arg as unknown, per-player cooldown,
	check + apply in one non-yielding block), System/Memory-Management (per-player state dropped
	on PlayerRemoving, one shared Heartbeat), System/Luau-Architecture (Init creates remotes).
	References: LihFolk "Pricing Curves and Upgrade Costs" (cost = base * growth^level, capped tracks).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local DroneConfig = require(ReplicatedStorage:WaitForChild("DroneConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local OrePool = require(script.Parent.Parent:WaitForChild("OrePool"))

local DataService = require(script.Parent:WaitForChild("DataService"))
local ForgeService = require(script.Parent:WaitForChild("ForgeService"))
local HeatService = require(script.Parent:WaitForChild("HeatService"))
local PlotService = require(script.Parent:WaitForChild("PlotService"))
local SplitterService = require(script.Parent:WaitForChild("SplitterService"))

local log = Logger.new("DropperService")

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local BUY_COOLDOWN = 0.15 -- seconds between purchase requests per player (fast clicking is fine)
local BROADCAST_INTERVAL = 0.1 -- batch BallsSpawned to at most 10 fires per second

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Ball = OrePool.Ore -- state "belt" while on the conveyor

type PlayerState = {
	profile: DataService.Profile,
	stats: Config.Stats,
	currencyValue: NumberValue, -- leaderstats.Currency
	researchValue: NumberValue, -- leaderstats["Research Data"]
	rebirthsValue: IntValue, -- leaderstats.Rebirths
	plot: PlotService.PlotInfo?, -- nil = visitor (no free plot)
	nextDropAt: number,
	lastEntryAt: number, -- when the last ball landed on the belt (enforces spacing)
	balls: { Ball }, -- in flight on this plot
	dirty: boolean, -- currency changed this frame
}

type Fields = {
	_maid: Maid.Maid,
	_states: { [Player]: PlayerState },
	_lastBuy: { [Player]: number },
	_outbox: { Remotes.BallSpawn },
	_droneBoosts: { [Player]: DroneConfig.Boosts }, -- set by DroneService (kept apart: callback order)
	_lastBroadcast: number,
	_buyRemote: RemoteFunction?,
	_spawnRemote: RemoteEvent?,
	_rng: Random,
}

local DropperService = {}
DropperService.__index = DropperService

export type DropperService = typeof(setmetatable({} :: Fields, DropperService))

function DropperService.new(): DropperService
	local self: Fields = {
		_maid = Maid.new(),
		_states = {},
		_lastBuy = {},
		_outbox = {},
		_droneBoosts = {},
		_lastBroadcast = 0,
		_buyRemote = nil,
		_spawnRemote = nil,
		_rng = Random.new(),
	}
	return setmetatable(self, DropperService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function DropperService.Init(self: DropperService)
	self._buyRemote = Remotes.createBuyUpgrade()
	self._spawnRemote = Remotes.createBallsSpawned()

	-- Plots are assigned only after data loads (a failed load never holds a plot).
	DataService:OnProfileLoaded(function(player: Player, profile: DataService.Profile)
		self:_setupPlayer(player, profile)
	end)

	-- Factory wiring: forge output -> splitter -> reward. Callbacks instead of requires keep the
	-- dependency graph one-way (DropperService -> Forge/Splitter/Heat, never back).
	ForgeService:SetOutput(function(player: Player, ore: OrePool.Ore, now: number)
		self:_route(player, ore, now)
	end)
	SplitterService:SetRewardSink(function(player: Player, path: Config.Path, amount: number)
		self:_reward(player, path, amount)
	end)
end

function DropperService.Start(self: DropperService)
	local buyRemote = self._buyRemote :: RemoteFunction
	buyRemote.OnServerInvoke = function(player: Player, id: unknown): Remotes.BuyResult
		return self:_onBuy(player, id)
	end
	self._maid:Give(function()
		buyRemote.OnServerInvoke = function(): Remotes.BuyResult
			return { ok = false, message = "Shop closed" }
		end
	end)

	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		local state = self._states[player]
		if state then
			for _, ball in state.balls do
				OrePool.release(ball)
			end
		end
		self._states[player] = nil
		self._lastBuy[player] = nil
		self._droneBoosts[player] = nil
	end))

	-- One shared loop for every plot (Memory-Management: no per-ball threads or tweens).
	self._maid:Give(RunService.Heartbeat:Connect(function()
		self:_step(Workspace:GetServerTimeNow())
	end))
end

function DropperService.Destroy(self: DropperService)
	table.clear(self._states)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Player setup
--------------------------------------------------------------------------------

function DropperService._setupPlayer(self: DropperService, player: Player, profile: DataService.Profile)
	-- leaderstats: the folder name and child names are what the player list shows.
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"
	local currencyValue = Instance.new("NumberValue") -- NumberValue: no int overflow at late game
	currencyValue.Name = "Currency"
	currencyValue.Value = profile.currency
	currencyValue.Parent = leaderstats
	local researchValue = Instance.new("NumberValue")
	researchValue.Name = "Research Data"
	researchValue.Value = profile.research
	researchValue.Parent = leaderstats
	local rebirthsValue = Instance.new("IntValue")
	rebirthsValue.Name = "Rebirths"
	rebirthsValue.Value = profile.rebirths
	rebirthsValue.Parent = leaderstats
	leaderstats.Parent = player -- destroyed with the player; nothing to clean

	local now = Workspace:GetServerTimeNow()
	local state: PlayerState = {
		profile = profile,
		stats = Config.computeStats(profile.upgrades, profile.rebirths),
		currencyValue = currencyValue,
		researchValue = researchValue,
		rebirthsValue = rebirthsValue,
		plot = PlotService:Assign(player),
		nextDropAt = now + 1,
		lastEntryAt = 0,
		balls = {},
		dirty = false,
	}
	self._states[player] = state
	if state.plot then
		HeatService:Register(player) -- only plot owners can overclock
	end
	self:_publish(player, state)
end

-- Mirrors levels and lifetime earnings as attributes so the shop UI can render them.
-- Attributes set by the client never replicate back, so this is display-only.
function DropperService._publish(_self: DropperService, player: Player, state: PlayerState)
	for _, id in Config.order() do
		player:SetAttribute(`Upg_{id}`, state.profile.upgrades[id])
	end
	player:SetAttribute("TotalEarned", state.profile.totalEarned)
	state.currencyValue.Value = state.profile.currency
	state.researchValue.Value = state.profile.research
	state.rebirthsValue.Value = state.profile.rebirths
	player:SetAttribute("Rebirths", state.profile.rebirths)
	if state.plot then
		HeatService:SetModifiers(player, state.stats.heatRiseMult, state.stats.overheatPenalty)
		local model = state.plot.model
		model:SetAttribute("ForgeEnabled", state.stats.forge) -- display only
		local forgePart = model:FindFirstChild("Forge")
		if forgePart and forgePart:IsA("BasePart") then
			forgePart.Transparency = if state.stats.forge then 0 else 0.75
		end
	end
end

--------------------------------------------------------------------------------
-- Game loop
--------------------------------------------------------------------------------

function DropperService._step(self: DropperService, now: number)
	for player, state in self._states do
		local plot = state.plot
		if plot then
			-- 1. Drop on schedule. If the server hitched, skip missed drops instead of bursting.
			--    Overheat halts every dropper on the plot; Overclock divides the interval.
			-- Drones: finalSpeedMultiplier = (1 + sumDroneSpeedBonus) * overclock (DroneConfig).
			local overclock, halted = HeatService:GetDropModifiers(player)
			local drones = self._droneBoosts[player]
			local speed = DroneConfig.finalSpeedMultiplier(if drones then drones.speed else 0, overclock)
			local interval = state.stats.dropInterval / speed
			if halted then
				state.nextDropAt = math.max(state.nextDropAt, now + interval) -- no burst on restart
			elseif now >= state.nextDropAt then
				self:_drop(state, plot, now, interval, if drones then drones.ore else 0)
				state.nextDropAt += interval
				if state.nextDropAt < now then
					state.nextDropAt = now + interval
				end
			elseif state.nextDropAt - now > interval then
				state.nextDropAt = now + interval -- overclock just started: do not wait out the slow interval
			end

			-- 2. Belt end: into the forge if owned (a full queue skips it), else straight to the splitter.
			--    Swap-remove keeps this O(n) with no table churn.
			local balls = state.balls
			local i = 1
			while i <= #balls do
				local ball = balls[i]
				if now >= ball.arriveAt then
					balls[i] = balls[#balls]
					balls[#balls] = nil
					if not (state.stats.forge and ForgeService:Enqueue(player, ball, now)) then
						self:_route(player, ball, now)
					end
				else
					i += 1
				end
			end
		end

		-- Mirror to leaderstats once per frame at most (also covers Grant() for visitors).
		if state.dirty then
			state.dirty = false
			state.currencyValue.Value = state.profile.currency
			player:SetAttribute("TotalEarned", state.profile.totalEarned)
			state.researchValue.Value = state.profile.research
		end
	end

	-- Splitter deliveries (rewards) and its client batch run on this same loop.
	SplitterService:Step(now)

	-- 3. Batched broadcast so every client can draw every plot.
	if #self._outbox > 0 and now - self._lastBroadcast >= BROADCAST_INTERVAL then
		self._lastBroadcast = now
		local batch = self._outbox
		self._outbox = {}
		local remote = self._spawnRemote
		if remote then
			remote:FireAllClients(batch)
		end
	end
end

-- Schedules 1 ball (+1 on a Multi-Drop roll). A ball only enters the belt if it keeps
-- BALL_SPACING from the previous one, so belt speed caps throughput (speed / spacing).
function DropperService._drop(
	self: DropperService,
	state: PlayerState,
	plot: PlotService.PlotInfo,
	now: number,
	interval: number,
	droneOre: number
)
	local stats = state.stats
	local count = if self._rng:NextNumber() < stats.extraBallChance then 2 else 1
	local gap = Config.BALL_SPACING / stats.beltSpeed
	local travel = plot.beltLength / stats.beltSpeed
	-- finalOreMultiplier = 1 + sumDroneOreBonus + rebirthBonus (additive; DroneConfig).
	local oreMult = DroneConfig.finalOreMultiplier(droneOre, Config.REBIRTH_BONUS * state.profile.rebirths)
	local value = stats.ballValue * stats.multiplier * oreMult

	for _ = 1, count do
		-- Ore Grade research: some drops start at tier 2, worth exactly what a merge would make.
		local tier = if stats.tier2Chance > 0 and self._rng:NextNumber() < stats.tier2Chance then 2 else 1
		local oreValue = if tier == 2 then Config.mergeValue(1, value, value) :: number else value
		local earliestEntry = now + Config.FALL_TIME
		local entryAt = math.max(earliestEntry, state.lastEntryAt + gap)
		if entryAt - earliestEntry > interval then
			break -- belt saturated: this drop is lost (upgrade Conveyor Speed!)
		end
		state.lastEntryAt = entryAt
		local arriveAt = entryAt + travel
		local ore = OrePool.acquire(tier, oreValue, "belt")
		ore.arriveAt = arriveAt
		table.insert(state.balls, ore)
		table.insert(self._outbox, {
			plot = plot.model.Name,
			spawnAt = entryAt - Config.FALL_TIME,
			entryAt = entryAt,
			arriveAt = arriveAt,
			value = oreValue,
		})
	end
end

--------------------------------------------------------------------------------
-- Factory hand-offs
--------------------------------------------------------------------------------

-- Belt end / forge output -> splitter. An ore whose owner has gone is just released.
function DropperService._route(self: DropperService, player: Player, ore: OrePool.Ore, now: number)
	local state = self._states[player]
	local plot = if state then state.plot else nil
	if not (state and plot and SplitterService:Route(player, plot.model.Name, ore, now, state.stats.creditMult)) then
		OrePool.release(ore)
	end
end

-- Splitter delivery: Path A pays Currency (and lifetime earnings), Path B pays Research Data.
function DropperService._reward(self: DropperService, player: Player, path: Config.Path, amount: number)
	local state = self._states[player]
	if not state then
		return
	end
	if path == "A" then
		state.profile.currency += amount
		state.profile.totalEarned += amount
	else
		state.profile.research += amount
	end
	state.dirty = true
end

--------------------------------------------------------------------------------
-- Purchases (never trust the client)
--------------------------------------------------------------------------------

local function fail(message: string): Remotes.BuyResult
	return { ok = false, message = message }
end

function DropperService._onBuy(self: DropperService, player: Player, id: unknown): Remotes.BuyResult
	-- Rate limit first: cheapest check.
	local clock = os.clock()
	if clock - (self._lastBuy[player] or 0) < BUY_COOLDOWN then
		return fail("Slow down")
	end
	self._lastBuy[player] = clock

	-- Type-check: must be a known upgrade id string.
	if not Config.isUpgradeId(id) then
		log:Warn("_onBuy", "Rejected invalid upgrade id", "NET_101", { userId = player.UserId })
		return fail("Unknown upgrade")
	end
	local upgradeId = id :: Config.UpgradeId

	local state = self._states[player]
	if not state then
		return fail("Still loading")
	end

	-- Check and apply in one block with no yields, so two requests cannot both pass the check.
	local profile = state.profile
	local level = profile.upgrades[upgradeId]
	if not Config.isUnlocked(upgradeId, profile.upgrades, profile.totalEarned) then
		return fail(Config.unlockText(upgradeId))
	end
	local cost = Config.costFor(upgradeId, level)
	if cost == nil then
		return fail("Max level")
	end
	-- Research upgrades are paid in Research Data, everything else in Currency.
	local paysResearch = Config.costCurrency(upgradeId) == "Research"
	if paysResearch then
		if profile.research < cost then
			return fail("Not enough Research Data")
		end
		profile.research -= cost
	else
		if profile.currency < cost then
			return fail("Not enough Currency")
		end
		profile.currency -= cost
	end
	profile.upgrades[upgradeId] = level + 1
	state.stats = Config.computeStats(profile.upgrades, profile.rebirths)
	self:_publish(player, state)
	return { ok = true, message = `{Config.getUpgrade(upgradeId).name} Lv {level + 1}` }
end

--------------------------------------------------------------------------------
-- Public API (for future services: rebirth, game passes, admin tools)
--------------------------------------------------------------------------------

-- Equipped drone boosts (absolute sums from DroneConfig.computeBoosts; calling again replaces them).
function DropperService.SetDroneBoosts(self: DropperService, player: Player, boosts: DroneConfig.Boosts)
	self._droneBoosts[player] = { ore = boosts.ore, speed = boosts.speed }
end

-- Recomputes stats from the profile and republishes everything (after a rebirth or other bulk change).
function DropperService.RefreshStats(self: DropperService, player: Player)
	local state = self._states[player]
	if state then
		state.stats = Config.computeStats(state.profile.upgrades, state.profile.rebirths)
		self:_publish(player, state)
	end
end

-- Re-mirrors Currency / Research Data to leaderstats next frame (after another service changed the profile).
function DropperService.MarkDirty(self: DropperService, player: Player)
	local state = self._states[player]
	if state then
		state.dirty = true
	end
end

-- Adds currency server-side (e.g. a dev product). Amount must be a positive finite number.
function DropperService.Grant(self: DropperService, player: Player, amount: number): boolean
	local state = self._states[player]
	if not state or amount ~= amount or amount <= 0 or amount == math.huge then
		return false
	end
	state.profile.currency += amount
	state.profile.totalEarned += amount
	state.dirty = true
	return true
end

return DropperService.new()
