--!strict
--[[
	DataService (ServerScriptService.Services)
	The ONLY code that calls DataStore APIs. Other services mutate the live profile it hands out;
	it saves on autosave, on leave and on shutdown.

	Standards: System/DataStore-Protocol §1–§4 (one owner, session lock, UpdateAsync only, withRetry
	+ backoff, never save unloaded data, sanitize on load, BindToClose), System/Memory-Management
	(profiles dropped on PlayerRemoving), System/Luau-Architecture (Init does not yield).
	Adapted from Projects/Dropper/src/server/Services/DataService.luau (Service boilerplate).

	Studio: if DataStores are unreachable, a fresh profile is used and NEVER saved. Live servers kick.
]]

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local LaneConfig = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local PetConfig = require(ReplicatedStorage:WaitForChild("PetConfig"))
local RetentionConfig = require(ReplicatedStorage:WaitForChild("RetentionConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local log = Logger.new("DataService")

local LOCK_TTL = 1800
local MAX_RETRIES = 4
local LOCK_ATTEMPTS = 3
local LOCK_WAIT = 4
local AUTOSAVE_INTERVAL = 90
local SHUTDOWN_BUDGET = 25
local SAVE_SOON_GAP = 7 -- DataStore allows 1 write / 6 s / key

export type Profile = {
	version: number,
	clones: number, -- total clones (fractional allowed; display floors)
	lastSeen: number, -- os.time() of the last server tick; drives offline gain
	rebirths: number,
	-- Barricade lane (DATA_VERSION 2). v1 saves load as coins 0, zone 1, wallsBroken 0.
	coins: number,
	zone: number, -- current zone, 1..ZONE_COUNT, or ZONE_COUNT + 1 when the lane is complete
	wallsBroken: number, -- walls broken in the current zone, 0..WALLS_PER_ZONE - 1
	-- Pets (DATA_VERSION 3). v2 saves load with none. Never reset by rebirth.
	pets: { [string]: PetConfig.PetRecord }, -- guid -> record, at most PetConfig.MAX_OWNED
	equippedPets: { string }, -- guids, unique, each in `pets`, at most PetConfig.ABS_MAX_SLOTS
	-- Raids (DATA_VERSION 4). v3 saves load with an empty vault and no shield.
	vault: { VaultEgg }, -- incubating eggs, at most PetConfig.ABS_MAX_VAULT; stealable
	shieldUntil: number, -- os.time(); raids against this player are refused before it
	-- Shop (DATA_VERSION 5): last ShopConfig.MAX_RECEIPTS processed receipt ids (idempotency).
	receipts: { string },
	-- Retention (DATA_VERSION 6). v5 saves load as never-claimed with no codes.
	dailyDay: number, -- RetentionConfig.dayNumber of the last daily claim (0 = never)
	dailyStreak: number, -- streak day of that claim, 0..RetentionConfig.CYCLE
	codes: { string }, -- redeemed codes (uppercase), at most RetentionConfig.MAX_REDEEMED
	-- Analytics (DATA_VERSION 7): bitmask of onboarding funnel steps already logged (TelemetryService).
	onboardSteps: number,
}

export type VaultEgg = { zone: number, readyAt: number } -- readyAt = os.time() it hatches

type Stored = { lock: { jobId: string, time: number }?, data: { [string]: any } }
type LoadedCallback = (player: Player, profile: Profile, isNew: boolean) -> ()

type Fields = {
	_maid: Maid.Maid,
	_store: DataStore?,
	_profiles: { [Player]: Profile },
	_canSave: { [Player]: boolean },
	_loadedCallbacks: { LoadedCallback },
	_pendingSaves: number,
	_lastSoonSave: { [Player]: number },
	_soonQueued: { [Player]: boolean },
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

local function nonNegativeNumber(value: unknown, fallback: number): number
	if typeof(value) ~= "number" or value ~= value or value == math.huge or value < 0 then
		return fallback
	end
	return value
end

-- Protocol rule 7: never trust stored data.
-- Keeps valid pet records only (string id, known rarity, zone in range), at most MAX_OWNED.
local function sanitizePets(raw: unknown): { [string]: PetConfig.PetRecord }
	local pets: { [string]: PetConfig.PetRecord } = {}
	if typeof(raw) ~= "table" then
		return pets
	end
	local owned = 0
	for id, rec in raw :: { [any]: any } do
		if owned >= PetConfig.MAX_OWNED then
			break
		end
		if
			typeof(id) == "string"
			and #id <= PetConfig.MAX_ID_LENGTH
			and typeof(rec) == "table"
			and PetConfig.isRarity(rec.rarity)
			and typeof(rec.zone) == "number"
			and rec.zone == math.floor(rec.zone)
			and rec.zone >= 1
			and rec.zone <= LaneConfig.ZONE_COUNT
		then
			pets[id] = { zone = rec.zone, rarity = rec.rarity }
			owned += 1
		end
	end
	return pets
end

local function sanitizeEquipped(raw: unknown, pets: { [string]: PetConfig.PetRecord }): { string }
	local equipped: { string } = {}
	if typeof(raw) ~= "table" then
		return equipped
	end
	for _, id in raw :: { any } do
		if #equipped >= PetConfig.ABS_MAX_SLOTS then
			break
		end
		if typeof(id) == "string" and pets[id] and not table.find(equipped, id) then
			table.insert(equipped, id)
		end
	end
	return equipped
end

local function sanitizeVault(raw: unknown): { VaultEgg }
	local vault: { VaultEgg } = {}
	if typeof(raw) ~= "table" then
		return vault
	end
	for _, egg in raw :: { any } do
		if #vault >= PetConfig.ABS_MAX_VAULT then
			break
		end
		if
			typeof(egg) == "table"
			and typeof(egg.zone) == "number"
			and egg.zone == math.floor(egg.zone)
			and egg.zone >= 1
			and egg.zone <= LaneConfig.ZONE_COUNT
		then
			table.insert(vault, { zone = egg.zone, readyAt = math.floor(nonNegativeNumber(egg.readyAt, 0)) })
		end
	end
	return vault
end

local MAX_RECEIPTS = 50 -- = ShopConfig.MAX_RECEIPTS (kept local: DataService has no shop dependency)
local MAX_RECEIPT_LENGTH = 64

local function sanitizeReceipts(raw: unknown): { string }
	local out: { string } = {}
	if typeof(raw) ~= "table" then
		return out
	end
	for _, id in raw :: { any } do
		if #out >= MAX_RECEIPTS then
			break
		end
		if typeof(id) == "string" and #id <= MAX_RECEIPT_LENGTH then
			table.insert(out, id)
		end
	end
	return out
end

local function sanitizeCodes(raw: unknown): { string }
	local out: { string } = {}
	if typeof(raw) ~= "table" then
		return out
	end
	for _, code in raw :: { any } do
		if #out >= RetentionConfig.MAX_REDEEMED then
			break
		end
		local normalized = RetentionConfig.normalizeCode(code)
		if normalized and not table.find(out, normalized) then
			table.insert(out, normalized)
		end
	end
	return out
end

function DataService.sanitize(raw: unknown): Profile
	local data: { [string]: any } = if typeof(raw) == "table" then raw :: any else {}
	local pets = sanitizePets(data.pets)
	return {
		vault = sanitizeVault(data.vault),
		receipts = sanitizeReceipts(data.receipts),
		dailyDay = math.floor(nonNegativeNumber(data.dailyDay, 0)),
		dailyStreak = math.clamp(math.floor(nonNegativeNumber(data.dailyStreak, 0)), 0, RetentionConfig.CYCLE),
		codes = sanitizeCodes(data.codes),
		onboardSteps = math.clamp(math.floor(nonNegativeNumber(data.onboardSteps, 0)), 0, 255),
		shieldUntil = math.floor(nonNegativeNumber(data.shieldUntil, 0)),
		pets = pets,
		equippedPets = sanitizeEquipped(data.equippedPets, pets),
		version = Config.DATA_VERSION,
		clones = Config.clampClones(nonNegativeNumber(data.clones, 0)),
		lastSeen = math.floor(nonNegativeNumber(data.lastSeen, 0)),
		rebirths = math.clamp(math.floor(nonNegativeNumber(data.rebirths, 0)), 0, 10_000),
		coins = math.floor(nonNegativeNumber(data.coins, 0)),
		zone = math.clamp(math.floor(nonNegativeNumber(data.zone, 1)), 1, LaneConfig.ZONE_COUNT + 1),
		wallsBroken = math.clamp(math.floor(nonNegativeNumber(data.wallsBroken, 0)), 0, LaneConfig.WALLS_PER_ZONE - 1),
	}
end

local function keyFor(player: Player): string
	return `player_{player.UserId}`
end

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

function DataService.Init(self: DataService)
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

-- Returns (profile, lockHeld, isNew).
function DataService._loadOnce(self: DataService, player: Player): (Profile?, boolean, boolean)
	local store = self._store
	if not store then
		return nil, false, false
	end
	local lockHeld = false
	local isNew = false
	local ok, stored = withRetry("Load", function()
		return store:UpdateAsync(keyFor(player), function(old: Stored?): Stored?
			local current: Stored = old or { data = {} }
			isNew = old == nil
			local lock = current.lock
			if lock and lock.jobId ~= game.JobId and os.time() - lock.time < LOCK_TTL then
				lockHeld = true
				return nil
			end
			lockHeld = false
			current.lock = { jobId = game.JobId, time = os.time() }
			return current
		end)
	end)
	if not ok or lockHeld or stored == nil then
		return nil, lockHeld, false
	end
	return DataService.sanitize((stored :: Stored).data), false, isNew
end

function DataService._save(self: DataService, player: Player, release: boolean): boolean
	local store = self._store
	local profile = self._profiles[player]
	if not (store and profile and self._canSave[player]) then
		return false
	end
	-- Snapshot now so changes during the (yielding) write cannot tear it.
	local snapshot = table.clone(profile)
	local pets: { [string]: PetConfig.PetRecord } = {}
	for id, rec in profile.pets do
		pets[id] = table.clone(rec)
	end
	snapshot.pets = pets
	snapshot.equippedPets = table.clone(profile.equippedPets)
	local vault: { VaultEgg } = {}
	for i, egg in profile.vault do
		vault[i] = table.clone(egg)
	end
	snapshot.vault = vault
	snapshot.receipts = table.clone(profile.receipts)
	snapshot.codes = table.clone(profile.codes)

	self._pendingSaves += 1
	local ok = withRetry("Save", function()
		return store:UpdateAsync(keyFor(player), function(old: Stored?): Stored?
			if old and old.lock and old.lock.jobId ~= game.JobId then
				return nil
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

function DataService._onPlayerAdded(self: DataService, player: Player)
	if self._profiles[player] then
		return
	end

	local profile: Profile? = nil
	local isNew = false
	for attempt = 1, LOCK_ATTEMPTS do
		local loaded, lockHeld, fresh = self:_loadOnce(player)
		profile, isNew = loaded, fresh
		if profile or not lockHeld then
			break
		end
		if attempt < LOCK_ATTEMPTS then
			task.wait(LOCK_WAIT)
		end
	end

	local canSave = profile ~= nil
	if not profile then
		if RunService:IsStudio() then
			log:Warn("Load", "Studio: DataStore unavailable, using an unsaved profile", "DATA_201", { userId = player.UserId })
			profile = DataService.sanitize(nil)
			isNew = true
		else
			log:Error("Load", "Profile failed to load; kicking", "DATA_202", { userId = player.UserId })
			player:Kick("Your data could not be loaded. Please rejoin in a moment.")
			return
		end
	end

	if player.Parent ~= Players then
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
		task.spawn(callback, player, profile :: Profile, isNew)
	end
end

function DataService._onPlayerRemoving(self: DataService, player: Player)
	if not self._profiles[player] then
		return
	end
	self:_save(player, true)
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
	task.wait()
	while self._pendingSaves > 0 and os.clock() < deadline do
		task.wait(0.1)
	end
end

-- Live profile (mutate in place). nil until loaded.
function DataService.GetProfile(self: DataService, player: Player): Profile?
	return self._profiles[player]
end

-- Saves now and yields until the write finishes (ProcessReceipt must persist a grant before
-- returning PurchaseGranted). True if written. The Studio fallback profile never saves -> false.
function DataService.SaveNow(self: DataService, player: Player): boolean
	return self:_save(player, false)
end

-- Whether this profile is persisted (false for the Studio fallback profile).
function DataService.CanSave(self: DataService, player: Player): boolean
	return self._canSave[player] == true
end

-- Saves soon in the background (keeps the session lock), for rare, valuable changes such as a
-- hatched pet. Coalesced: at most one write per SAVE_SOON_GAP per player; the write snapshots the
-- profile when it runs, so it includes every change made before it. (From Dropper's DataService.)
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

-- Register in Init, before Start (same contract as Dropper's DataService).
function DataService.OnProfileLoaded(self: DataService, callback: LoadedCallback)
	table.insert(self._loadedCallbacks, callback)
end

return DataService.new()
