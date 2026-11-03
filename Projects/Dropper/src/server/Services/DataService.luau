--!strict
--[[
	DataService (ServerScriptService.Services)
	The ONLY code that calls DataStore APIs. Other services read and change the live profile
	table it hands out; it saves that table on autosave, on leave and on shutdown.

	Standards: System/DataStore-Protocol §1–§4 (one owner, session lock, UpdateAsync only,
	withRetry + backoff, never save unloaded data, sanitize on load, BindToClose),
	System/Memory-Management (profile and callbacks dropped on PlayerRemoving),
	System/Luau-Architecture (Init does not yield; Start connects).
	Copied from Templates/Luau-Service-Boilerplate.luau.

	Studio note: an unpublished place (or one without "Enable Studio Access to API Services")
	cannot reach DataStores. In Studio only, a failed load falls back to a fresh profile that
	is NEVER saved, so you can still playtest. Live servers kick instead (Protocol rule 5).
]]

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local DroneConfig = require(ReplicatedStorage:WaitForChild("DroneConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local log = Logger.new("DataService")

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local LOCK_TTL = 1800 -- seconds; a lock older than this is stale and can be taken over
local MAX_RETRIES = 4 -- per DataStore call (delays 1, 2, 4, 8 s + jitter)
local LOCK_ATTEMPTS = 3 -- load attempts while another server still holds the lock
local LOCK_WAIT = 4 -- seconds between those attempts
local AUTOSAVE_INTERVAL = 90 -- Protocol rule 6: 60–120 s
local SHUTDOWN_BUDGET = 25 -- seconds of the 30 s BindToClose window we allow ourselves
local SAVE_SOON_GAP = 7 -- seconds between SaveSoon writes per key (DataStore allows 1 write / 6 s / key)

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

export type Profile = {
	version: number,
	currency: number,
	totalEarned: number, -- lifetime; drives the Ball Multiplier unlock
	research: number, -- Research Data (Splitter Path B); added in DATA_VERSION 2
	upgrades: Config.Levels,
	unlockedResearch: Config.Unlocked, -- set of owned tech-tree nodes; added in DATA_VERSION 3
	rebirths: number, -- completed rebirths; added in DATA_VERSION 4
	-- Mining Drones (DATA_VERSION 5). Never reset by RebirthService.
	drones: { [string]: StoredDrone }, -- unique id -> record
	equippedDrones: { string }, -- ids, at most DroneConfig.MAX_EQUIPPED, each in `drones`
	scrap: number, -- Scrap from salvaging (DATA_VERSION 6). Never reset by RebirthService.
	drillSlots: { number }, -- owned drill slot indices, sorted, always includes 1 (DATA_VERSION 7). Reset by Rebirth.
}

export type StoredDrone = { rarity: DroneConfig.Rarity, hatchedAt: number, level: number } -- level added in v6

type Stored = { lock: { jobId: string, time: number }?, data: { [string]: any } }

type LoadedCallback = (player: Player, profile: Profile) -> ()

type Fields = {
	_maid: Maid.Maid,
	_store: DataStore?,
	_profiles: { [Player]: Profile },
	_canSave: { [Player]: boolean }, -- false for the Studio fallback profile
	_loadedCallbacks: { LoadedCallback },
	_pendingSaves: number,
	_lastSoonSave: { [Player]: number }, -- os.clock() of the last SaveSoon write
	_soonQueued: { [Player]: boolean }, -- a SaveSoon write is already scheduled
}

local DataService = {}
DataService.__index = DataService

export type DataService = typeof(setmetatable({} :: Fields, DataService))

function DataService.new(): DataService
	local self: Fields = {
		_maid = Maid.new(),
		_store = nil,
		_profiles = {},
		_canSave = {},
		_loadedCallbacks = {},
		_pendingSaves = 0,
		_lastSoonSave = {},
		_soonQueued = {},
	}
	return setmetatable(self, DataService)
end

--------------------------------------------------------------------------------
-- Pure helpers (exported for tests)
--------------------------------------------------------------------------------

local function nonNegativeNumber(value: unknown, fallback: number): number
	if typeof(value) ~= "number" or value ~= value or value == math.huge or value < 0 then
		return fallback -- rejects NaN, inf and negatives
	end
	return value
end

-- v6 and older saves have no drillSlots -> the defaults ({ 1 }). Otherwise keep valid unique indices,
-- always include the default slots, and sort so iteration order is stable.
local function sanitizeDrillSlots(raw: unknown): { number }
	local owned = Config.defaultDrillSlots()
	if typeof(raw) == "table" then
		for _, v in raw :: { any } do
			if Config.isDrillSlotIndex(v) and not table.find(owned, v) then
				table.insert(owned, v)
			end
		end
	end
	table.sort(owned)
	return owned
end

-- Protocol rule 7: never trust stored data. Unknown keys are dropped, levels clamped to the catalog.
function DataService.sanitize(raw: unknown): Profile
	local data: { [string]: any } = if typeof(raw) == "table" then raw :: any else {}
	local levels = Config.newLevels()
	local rawUpgrades = data.upgrades
	if typeof(rawUpgrades) == "table" then
		for _, id in Config.order() do
			local lvl = nonNegativeNumber((rawUpgrades :: any)[id], 0)
			levels[id] = math.clamp(math.floor(lvl), 0, Config.getUpgrade(id).maxLevel)
		end
	end
	-- Tech tree: keep only known nodes stored as `true`, then drop any whose prerequisite is
	-- missing (hand-edited or corrupt data). researchOrder() is root-first, so one pass is enough.
	local unlocked: Config.Unlocked = {}
	local rawUnlocked = data.unlockedResearch
	if typeof(rawUnlocked) == "table" then
		for _, id in Config.researchOrder() do
			if (rawUnlocked :: any)[id] == true then
				unlocked[id] = true
			end
		end
	end
	for _, id in Config.researchOrder() do
		local required = Config.getResearchNode(id).RequiredNode
		if unlocked[id] and required and not unlocked[required] then
			unlocked[id] = nil
		end
	end

	-- Drones: keep valid records only (string id, known rarity), at most MAX_OWNED. Equipped ids must
	-- exist, be unique and number at most MAX_EQUIPPED. v4 and older saves have neither key -> empty.
	local drones: { [string]: StoredDrone } = {}
	local owned = 0
	local rawDrones = data.drones
	if typeof(rawDrones) == "table" then
		for id, rec in rawDrones :: { [any]: any } do
			if owned >= DroneConfig.MAX_OWNED then
				break
			end
			if
				typeof(id) == "string"
				and #id <= DroneConfig.MAX_ID_LENGTH
				and typeof(rec) == "table"
				and DroneConfig.isRarity(rec.rarity)
			then
				drones[id] = {
					rarity = rec.rarity,
					hatchedAt = nonNegativeNumber(rec.hatchedAt, 0),
					-- v5 records have no level -> 1; corrupt values are clamped into 1..MAX_LEVEL.
					level = math.clamp(math.floor(nonNegativeNumber(rec.level, 1)), 1, DroneConfig.MAX_LEVEL),
				}
				owned += 1
			end
		end
	end
	local equipped: { string } = {}
	local rawEquipped = data.equippedDrones
	if typeof(rawEquipped) == "table" then
		for _, id in rawEquipped :: { any } do
			if #equipped >= DroneConfig.MAX_EQUIPPED then
				break
			end
			if typeof(id) == "string" and drones[id] and not table.find(equipped, id) then
				table.insert(equipped, id)
			end
		end
	end

	local currency = nonNegativeNumber(data.currency, Config.STARTING_CURRENCY)
	return {
		version = Config.DATA_VERSION, -- v1 -> v2: `research` missing, defaults to 0 below
		currency = currency,
		totalEarned = math.max(nonNegativeNumber(data.totalEarned, 0), currency),
		research = nonNegativeNumber(data.research, 0),
		upgrades = levels,
		unlockedResearch = unlocked,
		rebirths = math.clamp(math.floor(nonNegativeNumber(data.rebirths, 0)), 0, Config.MAX_REBIRTHS),
		drones = drones,
		equippedDrones = equipped,
		scrap = math.floor(nonNegativeNumber(data.scrap, 0)),
		drillSlots = sanitizeDrillSlots(data.drillSlots),
	}
end

local function keyFor(player: Player): string
	return `player_{player.UserId}`
end

-- Protocol §2: pcall + exponential backoff with jitter.
local function withRetry<T>(label: string, fn: () -> T): (boolean, T?)
	local lastErr: unknown = nil
	for attempt = 1, MAX_RETRIES do
		local ok, result = pcall(fn)
		if ok then
			return true, result
		end
		lastErr = result
		if attempt < MAX_RETRIES then
			task.wait(2 ^ (attempt - 1) + math.random())
		end
	end
	log:Error(label, `DataStore call failed after {MAX_RETRIES} tries: {tostring(lastErr)}`, "DATA_201")
	return false, nil
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function DataService.Init(self: DataService)
	-- GetDataStore can throw in Studio when API access is off; we just run without saving.
	local ok, store = pcall(DataStoreService.GetDataStore, DataStoreService, Config.STORE_NAME)
	if ok then
		self._store = store
	else
		log:Warn("Init", `No DataStore access: {tostring(store)}`, "DATA_201")
	end
end

function DataService.Start(self: DataService)
	self._maid:Give(Players.PlayerAdded:Connect(function(player: Player)
		self:_onPlayerAdded(player)
	end))
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:_onPlayerRemoving(player)
	end))
	for _, player in Players:GetPlayers() do
		task.spawn(self._onPlayerAdded, self, player)
	end

	-- Autosave: refreshes each lock and limits loss on a crash.
	self._maid:Give(task.spawn(function()
		while true do
			task.wait(AUTOSAVE_INTERVAL)
			for player in self._profiles do
				task.spawn(self._save, self, player, false)
			end
		end
	end))

	game:BindToClose(function()
		self:_saveAllOnClose()
	end)
end

--------------------------------------------------------------------------------
-- Load / save
--------------------------------------------------------------------------------

-- Protocol §3: acquire the session lock inside UpdateAsync. Returns nil if held elsewhere or failed.
function DataService._loadOnce(self: DataService, player: Player): (Profile?, boolean)
	local store = self._store
	if not store then
		return nil, false
	end
	local lockHeld = false
	local ok, stored = withRetry("Load", function()
		return store:UpdateAsync(keyFor(player), function(old: Stored?): Stored?
			local current: Stored = old or { data = {} }
			local lock = current.lock
			if lock and lock.jobId ~= game.JobId and os.time() - lock.time < LOCK_TTL then
				lockHeld = true
				return nil -- another server owns this session; abort without writing
			end
			lockHeld = false
			current.lock = { jobId = game.JobId, time = os.time() }
			return current
		end)
	end)
	if not ok or lockHeld or stored == nil then
		return nil, lockHeld
	end
	return DataService.sanitize((stored :: Stored).data), false
end

function DataService._save(self: DataService, player: Player, release: boolean): boolean
	local store = self._store
	local profile = self._profiles[player]
	if not (store and profile and self._canSave[player]) then
		return false -- Protocol rule 5: never save a profile that did not load
	end
	-- Snapshot now so later in-place changes cannot tear the write.
	local snapshot = table.clone(profile)
	snapshot.upgrades = table.clone(profile.upgrades)
	snapshot.unlockedResearch = table.clone(profile.unlockedResearch)
	-- Drone records ARE mutated (level-up), so copy each one: the write must match the scrap it paid with.
	local drones: { [string]: StoredDrone } = {}
	for id, rec in profile.drones do
		drones[id] = table.clone(rec)
	end
	snapshot.drones = drones
	snapshot.equippedDrones = table.clone(profile.equippedDrones)
	snapshot.drillSlots = table.clone(profile.drillSlots)

	self._pendingSaves += 1
	local ok = withRetry("Save", function()
		return store:UpdateAsync(keyFor(player), function(old: Stored?): Stored?
			if old and old.lock and old.lock.jobId ~= game.JobId then
				return nil -- lost the lock; never overwrite another server's session
			end
			return {
				data = snapshot :: any,
				lock = if release then nil else { jobId = game.JobId, time = os.time() },
			}
		end)
	end)
	self._pendingSaves -= 1
	return ok
end

--------------------------------------------------------------------------------
-- Players
--------------------------------------------------------------------------------

function DataService._onPlayerAdded(self: DataService, player: Player)
	if self._profiles[player] then
		return
	end

	local profile: Profile? = nil
	for attempt = 1, LOCK_ATTEMPTS do
		local loaded, lockHeld = self:_loadOnce(player)
		profile = loaded
		if profile or not lockHeld then
			break -- success, or a real failure (no point waiting on a lock)
		end
		if attempt < LOCK_ATTEMPTS then
			task.wait(LOCK_WAIT) -- the previous server may still be saving
		end
	end

	local canSave = profile ~= nil
	if not profile then
		if RunService:IsStudio() then
			log:Warn("Load", "Studio: DataStore unavailable, using an unsaved profile", "DATA_201", { userId = player.UserId })
			profile = DataService.sanitize(nil)
		else
			log:Error("Load", "Profile failed to load; kicking", "DATA_202", { userId = player.UserId })
			player:Kick("Your data could not be loaded. Please rejoin in a moment.")
			return
		end
	end

	if player.Parent ~= Players then
		-- Left while loading: release the lock we just took, keep nothing.
		if canSave then
			self._profiles[player], self._canSave[player] = profile :: Profile, true
			self:_save(player, true)
			self._profiles[player], self._canSave[player] = nil, nil
		end
		return
	end

	self._profiles[player] = profile :: Profile
	self._canSave[player] = canSave
	for _, callback in self._loadedCallbacks do
		task.spawn(callback, player, profile :: Profile)
	end
end

function DataService._onPlayerRemoving(self: DataService, player: Player)
	if not self._profiles[player] then
		return
	end
	self:_save(player, true) -- final save releases the lock
	-- Memory-Management §3: drop every reference after the final save.
	self._profiles[player] = nil
	self._canSave[player] = nil
	self._lastSoonSave[player] = nil
	self._soonQueued[player] = nil
end

function DataService._saveAllOnClose(self: DataService)
	for player in self._profiles do
		task.spawn(self._onPlayerRemoving, self, player)
	end
	local deadline = os.clock() + SHUTDOWN_BUDGET
	task.wait() -- let the spawned saves register as pending
	while self._pendingSaves > 0 and os.clock() < deadline do
		task.wait(0.1)
	end
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Live profile table (mutate in place; it is saved as-is). nil until loaded.
function DataService.GetProfile(self: DataService, player: Player): Profile?
	return self._profiles[player]
end

-- Saves soon in the background (keeps the session lock), for rare, valuable changes such as a
-- tech-tree node. Calls are coalesced: at most one write per SAVE_SOON_GAP per player, and the
-- write snapshots the profile when it runs, so it always includes every change made before it.
function DataService.SaveSoon(self: DataService, player: Player)
	if not self._profiles[player] or self._soonQueued[player] then
		return
	end
	self._soonQueued[player] = true
	local waitFor = SAVE_SOON_GAP - (os.clock() - (self._lastSoonSave[player] or -math.huge))
	task.delay(math.max(0, waitFor), function()
		self._soonQueued[player] = nil
		if self._profiles[player] then
			self._lastSoonSave[player] = os.clock()
			self:_save(player, false)
		end
	end)
end

-- Runs `callback` for every profile that finishes loading (register in Init, before Start).
function DataService.OnProfileLoaded(self: DataService, callback: LoadedCallback)
	table.insert(self._loadedCallbacks, callback)
end

return DataService.new()
