--!strict
--[[
	CloneService (ServerScriptService.Services)
	Owns clone growth: +rate every second, taps (token bucket), offline gain on load,
	leaderstats display and the CloneState push to the owning client.

	Standards: System/Luau-Architecture (Init creates remotes, Start connects),
	System/Security-Standards §1–§3 (Tap carries no data; server derives every value; rate-limited;
	check + apply in one non-yielding block), System/Memory-Management (one Maid per player, loop
	thread cancelled on leave, player-keyed tables cleared).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local DataService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("DataService"))
local PetService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("PetService"))
local Entitlements = require(ServerScriptService:WaitForChild("Entitlements"))
local Shop = require(ReplicatedStorage:WaitForChild("ShopConfig"))

local log = Logger.new("CloneService")

local TICK = 1 -- seconds between spawn ticks
local REJECT_LOG_EVERY = 50 -- log NET_102 once per this many dropped taps per player

type Bucket = { tokens: number, last: number, rejected: number }

type Fields = {
	_maid: Maid.Maid,
	_playerMaids: { [Player]: Maid.Maid },
	_buckets: { [Player]: Bucket },
	_labels: { [Player]: StringValue },
	_tap: RemoteEvent?,
	_state: RemoteEvent?,
}

local CloneService = {}
CloneService.__index = CloneService

export type CloneService = typeof(setmetatable({} :: Fields, CloneService))

function CloneService.new(): CloneService
	local self: Fields = {
		_maid = Maid.new(),
		_playerMaids = {},
		_buckets = {},
		_labels = {},
		_tap = nil,
		_state = nil,
	}
	return setmetatable(self, CloneService)
end

function CloneService.Init(self: CloneService)
	self._tap = Remotes.createEvent("Tap")
	self._state = Remotes.createEvent("CloneState")
	DataService:OnProfileLoaded(function(player: Player, profile: DataService.Profile, isNew: boolean)
		self:_onProfileLoaded(player, profile, isNew)
	end)
end

function CloneService.Start(self: CloneService)
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:_onPlayerRemoving(player)
	end))
	local tap = self._tap
	if tap then
		self._maid:Give(tap.OnServerEvent:Connect(function(player: Player)
			self:_onTap(player) -- any extra arguments are ignored by design
		end))
	end
end

function CloneService.Destroy(self: CloneService)
	for player in self._playerMaids do
		self:_onPlayerRemoving(player)
	end
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Players
--------------------------------------------------------------------------------

function CloneService._onProfileLoaded(self: CloneService, player: Player, profile: DataService.Profile, isNew: boolean)
	if self._playerMaids[player] or player.Parent ~= Players then
		return
	end
	local maid = Maid.new()
	self._playerMaids[player] = maid
	self._buckets[player] = { tokens = Config.TAP_MAX_PER_SEC, last = os.clock(), rejected = 0 }

	-- Offline gain (never for a brand-new profile: lastSeen is 0).
	local now = os.time()
	if not isNew and profile.lastSeen > 0 then
		local gain = Config.offlineGain(self:GetRate(player), now - profile.lastSeen)
		if gain > 0 then
			profile.clones = Config.clampClones(profile.clones + gain)
			log:Info("offline", "Offline clones granted", nil, { userId = player.UserId, gain = gain })
		end
	end
	profile.lastSeen = now

	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"
	local label = Instance.new("StringValue")
	label.Name = "Clones"
	label.Parent = leaderstats
	leaderstats.Parent = player
	maid:Give(leaderstats)
	self._labels[player] = label

	self:_push(player)

	maid:Give(task.spawn(function()
		while player.Parent == Players do
			task.wait(TICK)
			local p = DataService:GetProfile(player)
			if not p then
				break
			end
			local rate = self:GetRate(player)
			local gain = rate * TICK
			if Entitlements.has(player, "AutoTap") then
				gain += Config.tapValue(rate) * Shop.AUTO_TAPS_PER_SEC * TICK -- Auto-Tap gamepass
			end
			p.clones = Config.clampClones(p.clones + gain)
			p.lastSeen = os.time()
			self:_push(player)
		end
	end))
end

function CloneService._onPlayerRemoving(self: CloneService, player: Player)
	local maid = self._playerMaids[player]
	self._playerMaids[player] = nil
	self._buckets[player] = nil
	self._labels[player] = nil
	if maid then
		maid:Clean()
	end
end

--------------------------------------------------------------------------------
-- Tap (intent only, token bucket)
--------------------------------------------------------------------------------

function CloneService._onTap(self: CloneService, player: Player)
	local bucket = self._buckets[player]
	local profile = DataService:GetProfile(player)
	if not (bucket and profile) then
		return
	end
	-- Refill + spend in one non-yielding block (Security-Standards §3.4).
	local now = os.clock()
	bucket.tokens = math.min(Config.TAP_MAX_PER_SEC, bucket.tokens + (now - bucket.last) * Config.TAP_MAX_PER_SEC)
	bucket.last = now
	if bucket.tokens < 1 then
		bucket.rejected += 1
		if bucket.rejected % REJECT_LOG_EVERY == 0 then
			log:Warn("tap", "Tap rate limit exceeded", "NET_102", { userId = player.UserId, rejected = bucket.rejected })
		end
		return
	end
	bucket.tokens -= 1
	profile.clones = Config.clampClones(profile.clones + Config.tapValue(self:GetRate(player)))
	self:_push(player)
end

--------------------------------------------------------------------------------
-- Display copy
--------------------------------------------------------------------------------

function CloneService._push(self: CloneService, player: Player)
	local profile = DataService:GetProfile(player)
	if not profile then
		return
	end
	local label = self._labels[player]
	if label then
		label.Value = Config.format(profile.clones)
	end
	local rate = self:GetRate(player)
	-- Attributes are the always-current display copy (a controller that connects after the first
	-- CloneState push reads these in Start); the event drives live updates.
	player:SetAttribute("Clones", profile.clones)
	player:SetAttribute("Rate", rate)
	player:SetAttribute("TapValue", Config.tapValue(rate))
	player:SetAttribute("Rebirths", profile.rebirths)
	local remote = self._state
	if remote then
		remote:FireClient(player, {
			clones = profile.clones,
			rate = rate,
			tapValue = Config.tapValue(rate),
			rebirths = profile.rebirths,
		})
	end
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Re-sends the display copy (after RebirthService resets the profile).
function CloneService.Refresh(self: CloneService, player: Player)
	self:_push(player)
end

-- Clones per second: base x (1 + equipped pet bonus) x rebirth multiplier x 2x Spawn pass.
function CloneService.GetRate(_self: CloneService, player: Player): number
	local profile = DataService:GetProfile(player)
	if not profile then
		return 0
	end
	local mult = if Entitlements.has(player, "Spawn2x") then Shop.SPAWN_PASS_MULT else 1 -- 2x Spawn gamepass
	return Config.spawnRate(PetService:GetBonus(player), profile.rebirths) * mult
end

return CloneService.new()
