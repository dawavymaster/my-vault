--!strict
--[[
	ProgressionService (ServerScriptService.Services)
	Loads player progression data, validates the island tier, and handles requests to
	unlock the next island tier.

	Sources: GDD/Core-Loop/Multi-Tier-Progression, Island-Tiers.
	Standards: Luau-Architecture (Init/Start), Security-Standards (intent-only remote, cooldown,
	atomic check+apply), Memory-Management (service Maid, player tables cleared on PlayerRemoving),
	Error-Handling-Protocols (Logger, codes), DataStore-Protocol (T-021 pending: session lock not yet applied).
	Built from Templates/Luau-Service-Boilerplate.luau. Refactor of the old ProgressionService.server.luau (T-017).

	Assumptions:
	- The island tier is stored per player. Crew island merging is not handled yet.
	- "Rep N" is checked against the player's highest faction reputation rank.

	Testing: `ProgressionService.new(deps)` injects a fake store, players container, wait and remote parent
	(Testing/TDD-Standards §5). The module returns a default instance for Runtime.server.luau.
]]

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local EconomyManager = require(ReplicatedStorage:WaitForChild("EconomyManager"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("Remotes"))

local log = Logger.new("ProgressionService")

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local DATA_VERSION = 1
local STORE_NAME = "PlayerProgression_v1"
local LOAD_RETRIES = 3
local AUTOSAVE_INTERVAL = 120
local REQUEST_COOLDOWN = 1

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

export type Profile = {
	version: number,
	islandTier: number,
	playerLevel: number,
	reputation: number,
	wallet: EconomyManager.Wallet,
	materials: { [string]: number },
}

export type TierDef = {
	name: string,
	scrap: number,
	material: string?,
	materialAmount: number,
	playerLevel: number,
	reputation: number,
	unlocks: { string },
}

export type UnlockResult = {
	ok: boolean,
	reason: string?,
	newTier: number?,
}

-- The subset of GlobalDataStore this service uses (real store is cast at the boundary).
export type Store = {
	GetAsync: (self: any, key: string) -> unknown,
	UpdateAsync: (self: any, key: string, transform: (unknown) -> unknown) -> unknown,
}

export type Deps = {
	store: Store?,
	players: Instance?, -- container players must be parented to (Players service)
	wait: ((seconds: number) -> ())?,
	clock: (() -> number)?,
	remoteParent: Instance?,
}

local ISLAND_TIERS: { TierDef } = {
	{ name = "Outpost", scrap = 0, material = nil, materialAmount = 0, playerLevel = 0, reputation = 0,
		unlocks = { "Workbench", "StorageCrate", "Dock" } },
	{ name = "Homestead", scrap = 5_000, material = "Stormglass", materialAmount = 200, playerLevel = 8, reputation = 0,
		unlocks = { "Forge", "Refinery", "Dock2" } },
	{ name = "Village", scrap = 25_000, material = "Aethersteel", materialAmount = 300, playerLevel = 0, reputation = 3,
		unlocks = { "AetherLathe", "MarketStall", "TrophyHall" } },
	{ name = "Citadel", scrap = 90_000, material = "Warden Alloy", materialAmount = 150, playerLevel = 0, reputation = 5,
		unlocks = { "RelicFoundry", "Skyport", "Garden" } },
	{ name = "Stormspire", scrap = 250_000, material = "Eye Shards", materialAmount = 50, playerLevel = 0, reputation = 7,
		unlocks = { "StormCrucible", "SquallLightningRod" } },
}
local MAX_TIER = #ISLAND_TIERS

type Fields = {
	_deps: Deps,
	_store: Store?,
	_maid: Maid.Maid, -- lifetime of the service
	_profiles: { [Player]: Profile },
	_dirty: { [Player]: boolean },
	_lastRequest: { [Player]: number },
	_remote: RemoteFunction?,
	_closing: boolean,
}

local ProgressionService = {}
ProgressionService.__index = ProgressionService
ProgressionService.Tiers = table.freeze(ISLAND_TIERS)
ProgressionService.MaxTier = MAX_TIER

export type ProgressionService = typeof(setmetatable({} :: Fields, ProgressionService))

--------------------------------------------------------------------------------
-- Validation (pure)
--------------------------------------------------------------------------------

local function toNonNegativeInt(value: unknown, default: number): number
	if typeof(value) ~= "number" or value ~= value or value < 0 or value == math.huge then
		return default
	end
	return math.floor(value)
end

-- Clamps a stored tier to 1..MAX_TIER. Anything invalid falls back to T1.
function ProgressionService.validateIslandTier(value: unknown): number
	local tier = toNonNegativeInt(value, 1)
	if tier < 1 or tier > MAX_TIER then
		return 1
	end
	return tier
end

-- Rebuilds stored data into a known Profile shape; never trusts the stored table.
function ProgressionService.sanitize(raw: unknown): Profile
	local data: { [string]: unknown } = if typeof(raw) == "table" then raw :: any else {}

	local wallet = EconomyManager.newWallet()
	local rawWallet = data.wallet
	if typeof(rawWallet) == "table" then
		for id: EconomyManager.CurrencyId in wallet do
			wallet[id] = toNonNegativeInt((rawWallet :: any)[id], 0)
		end
	end

	local materials: { [string]: number } = {}
	local rawMaterials = data.materials
	if typeof(rawMaterials) == "table" then
		for id, amount in rawMaterials :: { [unknown]: unknown } do
			if typeof(id) == "string" then
				materials[id] = toNonNegativeInt(amount, 0)
			end
		end
	end

	return {
		version = DATA_VERSION,
		islandTier = ProgressionService.validateIslandTier(data.islandTier),
		playerLevel = math.max(1, toNonNegativeInt(data.playerLevel, 1)),
		reputation = toNonNegativeInt(data.reputation, 0),
		wallet = wallet,
		materials = materials,
	}
end

function ProgressionService.checkRequirements(profile: Profile, req: TierDef): UnlockResult
	if profile.playerLevel < req.playerLevel then
		return { ok = false, reason = "PlayerLevelTooLow" }
	end
	if profile.reputation < req.reputation then
		return { ok = false, reason = "ReputationTooLow" }
	end
	if req.scrap > 0 then
		local spend = EconomyManager.canSpend(profile.wallet, "Scrap", req.scrap)
		if not spend.ok then
			return { ok = false, reason = spend.reason }
		end
	end
	local material = req.material
	if material and (profile.materials[material] or 0) < req.materialAmount then
		return { ok = false, reason = "InsufficientMaterials" }
	end
	return { ok = true }
end

local function keyFor(player: Player): string
	return "player_" .. player.UserId
end

--------------------------------------------------------------------------------
-- Construction
--------------------------------------------------------------------------------

function ProgressionService.new(deps: Deps?): ProgressionService
	local self: Fields = {
		_deps = deps or {},
		_store = nil,
		_maid = Maid.new(),
		_profiles = {},
		_dirty = {},
		_lastRequest = {},
		_remote = nil,
		_closing = false,
	}
	return setmetatable(self, ProgressionService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

-- Runs before any Start(). Must not yield. Resolves the store and creates the remote.
function ProgressionService.Init(self: ProgressionService)
	self._store = self._deps.store or (DataStoreService:GetDataStore(STORE_NAME) :: any)

	local remote = Remotes.createFunction("RequestIslandTierUnlock", self._deps.remoteParent)
	remote.OnServerInvoke = function(player: Player): UnlockResult
		return self:_onUnlockRequest(player)
	end
	self._remote = remote
	self._maid:Give(function()
		remote.OnServerInvoke = nil :: any
	end)
end

-- Runs after every Init(). May yield. Player events, autosave loop, shutdown save.
function ProgressionService.Start(self: ProgressionService)
	self._maid:Give(Players.PlayerAdded:Connect(function(player: Player)
		self:_onPlayerAdded(player)
	end))
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:_onPlayerRemoving(player)
	end))
	for _, player in Players:GetPlayers() do
		task.spawn(self._onPlayerAdded, self, player)
	end

	game:BindToClose(function()
		self:_saveAllOnClose()
	end)

	-- The one allowed autosave loop per Service (Memory-Management §1.4); cancelled through the Maid.
	self._maid:Give(task.spawn(function()
		while not self._closing do
			task.wait(AUTOSAVE_INTERVAL)
			for player in self._dirty do
				task.spawn(self.SaveProfile, self, player)
			end
		end
	end))
end

function ProgressionService.Destroy(self: ProgressionService)
	self._closing = true
	self._maid:Clean()
	table.clear(self._profiles)
	table.clear(self._dirty)
	table.clear(self._lastRequest)
end

--------------------------------------------------------------------------------
-- Persistence
--------------------------------------------------------------------------------

function ProgressionService._wait(self: ProgressionService, seconds: number)
	local waitFn = self._deps.wait
	if waitFn then
		waitFn(seconds)
	else
		task.wait(seconds)
	end
end

function ProgressionService.LoadProfile(self: ProgressionService, player: Player): Profile?
	local store = self._store
	assert(store, "ProgressionService.LoadProfile called before Init")
	for attempt = 1, LOAD_RETRIES do
		local ok, result = pcall(store.GetAsync, store, keyFor(player))
		if ok then
			return ProgressionService.sanitize(result)
		end
		log:Error("LoadProfile", `Load failed: {tostring(result)}`, "DATA_201", { userId = player.UserId, attempt = attempt })
		self:_wait(attempt)
	end
	return nil
end

function ProgressionService.SaveProfile(self: ProgressionService, player: Player): boolean
	local store = self._store
	local profile = self._profiles[player]
	if not (store and profile) then
		return false
	end
	local ok, err = pcall(store.UpdateAsync, store, keyFor(player), function(_old: unknown): unknown
		return profile
	end)
	if ok then
		self._dirty[player] = nil
	else
		log:Error("SaveProfile", `Save failed: {tostring(err)}`, "DATA_201", { userId = player.UserId })
	end
	return ok
end

function ProgressionService._saveAllOnClose(self: ProgressionService)
	self._closing = true
	local pending = 0
	for player in self._profiles do
		pending += 1
		task.spawn(function()
			self:SaveProfile(player)
			pending -= 1
		end)
	end
	while pending > 0 do
		task.wait()
	end
end

--------------------------------------------------------------------------------
-- Players
--------------------------------------------------------------------------------

function ProgressionService._publishAttributes(_self: ProgressionService, player: Player, profile: Profile)
	player:SetAttribute("IslandTier", profile.islandTier)
	player:SetAttribute("IslandTierName", ISLAND_TIERS[profile.islandTier].name)
end

function ProgressionService._onPlayerAdded(self: ProgressionService, player: Player)
	if self._profiles[player] then
		return -- already loaded (PlayerAdded raced the initial loop)
	end
	local profile = self:LoadProfile(player)
	if not profile then
		player:Kick("Your progress could not be loaded. Please rejoin.")
		return
	end
	if player.Parent ~= (self._deps.players or Players) then
		return -- left while loading
	end
	self._profiles[player] = profile
	self:_publishAttributes(player, profile)
end

function ProgressionService._onPlayerRemoving(self: ProgressionService, player: Player)
	if self._profiles[player] then
		self:SaveProfile(player)
	end
	self._profiles[player] = nil
	self._dirty[player] = nil
	self._lastRequest[player] = nil
end

--------------------------------------------------------------------------------
-- Remote handling (never trust the client)
--------------------------------------------------------------------------------

function ProgressionService._now(self: ProgressionService): number
	local clock = self._deps.clock
	return if clock then clock() else os.clock()
end

function ProgressionService._onUnlockRequest(self: ProgressionService, player: Player): UnlockResult
	local now = self:_now()
	local last = self._lastRequest[player]
	if last and now - last < REQUEST_COOLDOWN then
		return { ok = false, reason = "RateLimited" }
	end
	self._lastRequest[player] = now
	return self:UnlockNextTier(player)
end

--------------------------------------------------------------------------------
-- Public API (for other Services)
--------------------------------------------------------------------------------

function ProgressionService.GetProfile(self: ProgressionService, player: Player): Profile?
	return self._profiles[player]
end

function ProgressionService.UnlockNextTier(self: ProgressionService, player: Player): UnlockResult
	local profile = self._profiles[player]
	if not profile then
		return { ok = false, reason = "DataNotLoaded" }
	end

	local nextTier = profile.islandTier + 1
	if nextTier > MAX_TIER then
		return { ok = false, reason = "MaxTierReached" }
	end

	local req = ISLAND_TIERS[nextTier]
	local check = ProgressionService.checkRequirements(profile, req)
	if not check.ok then
		return check
	end

	-- Requirements are checked and costs deducted in the same synchronous block, so no yield can interleave.
	local scrap: EconomyManager.CurrencyId = "Scrap"
	profile.wallet[scrap] -= req.scrap
	local material = req.material
	if material then
		profile.materials[material] -= req.materialAmount
	end
	profile.islandTier = nextTier
	self._dirty[player] = true

	self:_publishAttributes(player, profile)
	task.spawn(self.SaveProfile, self, player)
	return { ok = true, newTier = nextTier }
end

return ProgressionService.new()
