--!strict
--[[
	RaidService (ServerScriptService.Services)
	The steal layer. GetRaidTargets lists the other players in this server (read-only board);
	Raid(targetUserId, percent, loot) validates every rule in RaidConfig, rolls the outcome with a
	server Random, applies casualties / loot / shields / cooldowns, refreshes both players and
	notifies the defender. Raids are same-server only (both profiles live here).

	Studio only: a "Training Dummy" target (userId -1, in-memory profile, reset after each raid)
	so raids can be playtested solo. Never created on live servers.

	Standards: System/Luau-Architecture, System/Security-Standards §1–§3 (args type-checked and
	snapped; brackets, shields, cooldowns and loot all derived on the server; check + apply in one
	non-yielding block), System/Memory-Management (per-player tables cleared on PlayerRemoving).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local ServerScriptService = game:GetService("ServerScriptService")

local Raid = require(ReplicatedStorage:WaitForChild("RaidConfig"))
local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local services = ServerScriptService:WaitForChild("Services")
local DataService = require(services:WaitForChild("DataService"))
local CloneService = require(services:WaitForChild("CloneService"))
local LaneService = require(services:WaitForChild("LaneService"))
local PetService = require(services:WaitForChild("PetService"))
local TelemetryService = require(services:WaitForChild("TelemetryService"))

local log = Logger.new("RaidService")

local BOARD_COOLDOWN = 0.5 -- GetRaidTargets
local REQUEST_COOLDOWN = 0.5 -- Raid
local DUMMY_ID = -1
local DUMMY_NAME = "Training Dummy (Studio)"

-- The subset of a profile a raid touches (real profiles and the dummy both fit).
type RaidProfile = {
	clones: number,
	coins: number,
	vault: { DataService.VaultEgg },
	shieldUntil: number,
}

type Fields = {
	_maid: Maid.Maid,
	_rng: Random,
	_board: RemoteFunction?,
	_raid: RemoteFunction?,
	_notice: RemoteEvent?,
	_fx: RemoteEvent?,
	_lastBoard: { [Player]: number },
	_lastRequest: { [Player]: number },
	_raidedAt: { [Player]: number }, -- os.time() of this player's last raid (raider cooldown)
	_pairAt: { [Player]: { [number]: number } }, -- attacker -> target userId -> os.time()
	_dummy: RaidProfile?,
}

local RaidService = {}
RaidService.__index = RaidService

export type RaidService = typeof(setmetatable({} :: Fields, RaidService))

function RaidService.new(): RaidService
	local self: Fields = {
		_maid = Maid.new(),
		_rng = Random.new(),
		_board = nil,
		_raid = nil,
		_notice = nil,
		_fx = nil,
		_lastBoard = {},
		_lastRequest = {},
		_raidedAt = {},
		_pairAt = {},
		_dummy = nil,
	}
	return setmetatable(self, RaidService)
end

local function newDummy(): RaidProfile
	return { clones = 100, coins = 1000, vault = { { zone = 1, readyAt = math.huge } }, shieldUntil = 0 }
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function RaidService.Init(self: RaidService)
	self._board = Remotes.createFunction("GetRaidTargets")
	self._raid = Remotes.createFunction("Raid")
	self._notice = Remotes.createEvent("RaidNotice")
	self._fx = Remotes.createEvent("RaidFx")
	if RunService:IsStudio() then
		self._dummy = newDummy()
	end
	-- New-player shield (only on a brand-new profile).
	DataService:OnProfileLoaded(function(_player: Player, profile: DataService.Profile, isNew: boolean)
		if isNew then
			profile.shieldUntil = os.time() + Raid.NEW_PLAYER_SHIELD
		end
	end)
end

function RaidService.Start(self: RaidService)
	local board, raid = self._board, self._raid
	if board then
		board.OnServerInvoke = function(player: Player): Remotes.RaidBoard?
			return self:_onBoard(player)
		end
		self._maid:Give(function()
			(board :: any).OnServerInvoke = nil
		end)
	end
	if raid then
		raid.OnServerInvoke = function(player: Player, targetId: unknown, percent: unknown, loot: unknown): (boolean, string, Remotes.RaidResult?)
			return self:_onRaid(player, targetId, percent, loot)
		end
		self._maid:Give(function()
			(raid :: any).OnServerInvoke = nil
		end)
	end
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._lastBoard[player] = nil
		self._lastRequest[player] = nil
		self._raidedAt[player] = nil
		self._pairAt[player] = nil
	end))
end

function RaidService.Destroy(self: RaidService)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Helpers
--------------------------------------------------------------------------------

local function cooled(map: { [Player]: number }, player: Player, gap: number): boolean
	local now = os.clock()
	if now - (map[player] or -math.huge) < gap then
		return false
	end
	map[player] = now
	return true
end

-- (profile, player or nil for the dummy, display name) for a target id, or nil.
function RaidService._target(self: RaidService, targetId: number): (RaidProfile?, Player?, string)
	if targetId == DUMMY_ID then
		return self._dummy, nil, DUMMY_NAME
	end
	local target = Players:GetPlayerByUserId(targetId)
	if not target then
		return nil, nil, ""
	end
	return DataService:GetProfile(target), target, target.DisplayName
end

function RaidService._pairLeft(self: RaidService, attacker: Player, targetId: number, now: number): number
	local pairMap = self._pairAt[attacker]
	local at = pairMap and pairMap[targetId]
	return if at then math.max(0, at + Raid.PAIR_COOLDOWN - now) else 0
end

function RaidService._raiderLeft(self: RaidService, attacker: Player, now: number): number
	local at = self._raidedAt[attacker]
	return if at then math.max(0, at + Raid.RAIDER_COOLDOWN - now) else 0
end

--------------------------------------------------------------------------------
-- Board (read-only)
--------------------------------------------------------------------------------

function RaidService._entry(self: RaidService, attacker: Player, me: RaidProfile, id: number, profile: RaidProfile, name: string, now: number): Remotes.RaidTarget
	return {
		userId = id,
		name = name,
		clones = math.floor(profile.clones),
		coins = profile.coins,
		vaultEggs = #profile.vault,
		shieldLeft = math.max(0, profile.shieldUntil - now),
		cooldownLeft = self:_pairLeft(attacker, id, now),
		bracket = Raid.bracket(me.clones, profile.clones),
	}
end

function RaidService._onBoard(self: RaidService, player: Player): Remotes.RaidBoard?
	if not cooled(self._lastBoard, player, BOARD_COOLDOWN) then
		return nil
	end
	local me = DataService:GetProfile(player)
	if not me then
		return nil
	end
	local now = os.time()
	local targets: { Remotes.RaidTarget } = {}
	for _, other in Players:GetPlayers() do
		local profile = if other ~= player then DataService:GetProfile(other) else nil
		if profile then
			table.insert(targets, self:_entry(player, me, other.UserId, profile, other.DisplayName, now))
		end
	end
	local dummy = self._dummy
	if dummy then
		table.insert(targets, self:_entry(player, me, DUMMY_ID, dummy, DUMMY_NAME, now))
	end
	return {
		targets = targets,
		clones = math.floor(me.clones),
		shieldLeft = math.max(0, me.shieldUntil - now),
		cooldownLeft = self:_raiderLeft(player, now),
	}
end

--------------------------------------------------------------------------------
-- Raid (never trust the client)
--------------------------------------------------------------------------------

function RaidService._onRaid(self: RaidService, player: Player, targetId: unknown, percentArg: unknown, lootArg: unknown): (boolean, string, Remotes.RaidResult?)
	if not cooled(self._lastRequest, player, REQUEST_COOLDOWN) then
		return false, "Slow down", nil
	end
	local percent = Raid.clampPercent(percentArg)
	if typeof(targetId) ~= "number" or targetId ~= math.floor(targetId) or not percent or not Raid.isLoot(lootArg) then
		log:Warn("raid", "Bad Raid args", "NET_101", { userId = player.UserId })
		return false, "Invalid request", nil
	end
	local loot = lootArg :: Raid.Loot
	local me = DataService:GetProfile(player)
	if not me then
		return false, "Not loaded", nil
	end
	if targetId == player.UserId then
		return false, "You can't raid yourself", nil
	end
	local target, targetPlayer, targetName = self:_target(targetId)
	if not target then
		return false, "Target not found", nil
	end

	-- Check + apply in one non-yielding block (Security-Standards §3.4).
	local now = os.time()
	local raiderLeft = self:_raiderLeft(player, now)
	if raiderLeft > 0 then
		return false, `Raid cooldown {Raid.clock(raiderLeft)}`, nil
	end
	local pairLeft = self:_pairLeft(player, targetId, now)
	if pairLeft > 0 then
		return false, `You raided them recently ({Raid.clock(pairLeft)})`, nil
	end
	if target.shieldUntil > now then
		return false, `{targetName} is shielded ({Raid.clock(target.shieldUntil - now)})`, nil
	end
	local bracket = Raid.bracket(me.clones, target.clones)
	if bracket ~= "ok" then
		return false, if bracket == "weak" then "Target is too weak for you" else "Target is too strong for you", nil
	end
	local sent = Raid.attackPower(me.clones, percent)
	if sent < 1 then
		return false, "Send at least 1 clone", nil
	end
	if loot == "egg" and #target.vault == 0 then
		return false, `{targetName} has no eggs in their vault`, nil
	end

	local defense = Raid.defensePower(target.clones)
	local chance = Raid.winChance(sent, defense)
	local won = Raid.resolve(sent, defense, self._rng:NextNumber())
	local lost = Raid.casualties(sent, won)

	me.clones = Config.clampClones(me.clones - lost)
	me.shieldUntil = 0 -- attacking drops your own shield
	self._raidedAt[player] = now
	local pairMap = self._pairAt[player] or {}
	pairMap[targetId] = now
	self._pairAt[player] = pairMap

	local result: Remotes.RaidResult = { won = won, chance = chance, lost = lost, coins = 0, eggZone = nil }
	if won then
		if loot == "coins" then
			local amount = math.min(target.coins, Raid.coinLoot(target.coins, Raid.isRaidingUp(me.clones + lost, target.clones)))
			target.coins -= amount
			me.coins += amount
			result.coins = amount
		else
			local zone = PetService:TakeVaultEgg(target)
			if zone then
				PetService:GiveStolenEgg(player, zone)
				result.eggZone = zone
			end
		end
		target.shieldUntil = now + Raid.RAIDED_SHIELD
	end

	log:Info("raid", if won then "Raid won" else "Raid lost", nil, {
		userId = player.UserId,
		target = targetId,
		sent = sent,
		chance = math.floor(chance * 100),
		coins = result.coins,
		egg = result.eggZone or 0,
	})

	TelemetryService:Onboard(player, TelemetryService.STEP.FirstRaid)
	TelemetryService:Custom(player, "Raid", if won then 1 else 0)
	TelemetryService:CoinSource(player, result.coins, "Gameplay", "RaidLoot")

	-- Cinematic for everyone nearby (outcome already applied above; this is display only).
	local fx = self._fx
	if fx then
		fx:FireAllClients({ attacker = player.UserId, target = targetId, won = won, sent = sent })
	end

	-- Refresh both sides' display copies.
	CloneService:Refresh(player)
	LaneService:Refresh(player)
	PetService:Refresh(player)
	if targetPlayer then
		LaneService:Refresh(targetPlayer)
		PetService:Refresh(targetPlayer)
		DataService:SaveSoon(targetPlayer)
		local notice = self._notice
		if notice then
			notice:FireClient(targetPlayer, { attacker = player.DisplayName, won = won, coins = result.coins, eggZone = result.eggZone })
		end
	elseif targetId == DUMMY_ID then
		self._dummy = newDummy() -- the dummy is always full again
	end
	DataService:SaveSoon(player)

	local message
	if won then
		message = if result.eggZone
			then `Raid won! Stole a {Lane.ZONES[result.eggZone].name} Egg (lost {Config.format(lost)} clones)`
			else `Raid won! Stole 💰 {Config.format(result.coins)} (lost {Config.format(lost)} clones)`
	else
		message = `Raid failed: lost {Config.format(lost)} clones`
	end
	return true, message, result
end

return RaidService.new()
