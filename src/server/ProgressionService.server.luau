--!strict
--[[
	ProgressionService (ServerScriptService)
	Loads player progression data, validates the island tier, and handles requests to
	unlock the next island tier.

	Sources: GDD/Core-Loop/Multi-Tier-Progression, Island-Tiers.

	Assumptions:
	- The island tier is stored per player. Crew island merging is not handled yet.
	- "Rep N" is checked against the player's highest faction reputation rank.
]]

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local EconomyManager = require(ReplicatedStorage:WaitForChild("EconomyManager"))

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Profile = {
	version: number,
	islandTier: number,
	playerLevel: number,
	reputation: number,
	wallet: EconomyManager.Wallet,
	materials: { [string]: number },
}

type TierDef = {
	name: string,
	scrap: number,
	material: string?,
	materialAmount: number,
	playerLevel: number,
	reputation: number,
	unlocks: { string },
}

type UnlockResult = {
	ok: boolean,
	reason: string?,
	newTier: number?,
}

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local DATA_VERSION = 1
local STORE = DataStoreService:GetDataStore("PlayerProgression_v1")
local LOAD_RETRIES = 3
local AUTOSAVE_INTERVAL = 120
local REQUEST_COOLDOWN = 1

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

--------------------------------------------------------------------------------
-- State
--------------------------------------------------------------------------------

local profiles: { [Player]: Profile } = {}
local dirty: { [Player]: boolean } = {}
local lastRequest: { [Player]: number } = {}

local function keyFor(player: Player): string
	return "player_" .. player.UserId
end

--------------------------------------------------------------------------------
-- Validation
--------------------------------------------------------------------------------

local function toNonNegativeInt(value: unknown, default: number): number
	if typeof(value) ~= "number" or value ~= value or value < 0 or value == math.huge then
		return default
	end
	return math.floor(value)
end

-- Clamps a stored tier to 1..MAX_TIER. Anything invalid falls back to T1.
local function validateIslandTier(value: unknown): number
	local tier = toNonNegativeInt(value, 1)
	if tier < 1 or tier > MAX_TIER then
		return 1
	end
	return tier
end

local function sanitize(raw: unknown): Profile
	local data: { [string]: unknown } = if typeof(raw) == "table" then raw :: any else {}

	local wallet = EconomyManager.newWallet()
	local rawWallet = data.wallet
	if typeof(rawWallet) == "table" then
		for id in wallet do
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
		islandTier = validateIslandTier(data.islandTier),
		playerLevel = math.max(1, toNonNegativeInt(data.playerLevel, 1)),
		reputation = toNonNegativeInt(data.reputation, 0),
		wallet = wallet,
		materials = materials,
	}
end

--------------------------------------------------------------------------------
-- Persistence
--------------------------------------------------------------------------------

local function loadProfile(player: Player): Profile?
	for attempt = 1, LOAD_RETRIES do
		local ok, result = pcall(function()
			return STORE:GetAsync(keyFor(player))
		end)
		if ok then
			return sanitize(result)
		end
		warn(`[ProgressionService] Load attempt {attempt} failed for {player.UserId}: {result}`)
		task.wait(attempt)
	end
	return nil
end

local function saveProfile(player: Player)
	local profile = profiles[player]
	if not profile then
		return
	end
	local ok, err = pcall(function()
		STORE:UpdateAsync(keyFor(player), function()
			return profile
		end)
	end)
	if ok then
		dirty[player] = nil
	else
		warn(`[ProgressionService] Save failed for {player.UserId}: {err}`)
	end
end

local function publishAttributes(player: Player, profile: Profile)
	player:SetAttribute("IslandTier", profile.islandTier)
	player:SetAttribute("IslandTierName", ISLAND_TIERS[profile.islandTier].name)
end

--------------------------------------------------------------------------------
-- Tier unlock
--------------------------------------------------------------------------------

local function checkRequirements(profile: Profile, req: TierDef): UnlockResult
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

local function unlockNextTier(player: Player): UnlockResult
	local profile = profiles[player]
	if not profile then
		return { ok = false, reason = "DataNotLoaded" }
	end

	local nextTier = profile.islandTier + 1
	if nextTier > MAX_TIER then
		return { ok = false, reason = "MaxTierReached" }
	end

	local req = ISLAND_TIERS[nextTier]
	local check = checkRequirements(profile, req)
	if not check.ok then
		return check
	end

	-- Requirements are checked and costs deducted in the same synchronous block, so no yield can interleave.
	profile.wallet.Scrap -= req.scrap
	local material = req.material
	if material then
		profile.materials[material] -= req.materialAmount
	end
	profile.islandTier = nextTier
	dirty[player] = true

	publishAttributes(player, profile)
	task.spawn(saveProfile, player)
	return { ok = true, newTier = nextTier }
end

--------------------------------------------------------------------------------
-- Remotes
--------------------------------------------------------------------------------

local remotes = ReplicatedStorage:FindFirstChild("Remotes")
if not remotes then
	local folder = Instance.new("Folder")
	folder.Name = "Remotes"
	folder.Parent = ReplicatedStorage
	remotes = folder
end

local unlockRemote = Instance.new("RemoteFunction")
unlockRemote.Name = "RequestIslandTierUnlock"
unlockRemote.Parent = remotes

unlockRemote.OnServerInvoke = function(player: Player): UnlockResult
	local now = os.clock()
	if now - (lastRequest[player] or 0) < REQUEST_COOLDOWN then
		return { ok = false, reason = "RateLimited" }
	end
	lastRequest[player] = now
	return unlockNextTier(player)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

local function onPlayerAdded(player: Player)
	local profile = loadProfile(player)
	if not profile then
		player:Kick("Your progress could not be loaded. Please rejoin.")
		return
	end
	if player.Parent ~= Players then
		return -- left while loading
	end
	profiles[player] = profile
	publishAttributes(player, profile)
end

local function onPlayerRemoving(player: Player)
	if profiles[player] then
		saveProfile(player)
	end
	profiles[player] = nil
	dirty[player] = nil
	lastRequest[player] = nil
end

Players.PlayerAdded:Connect(onPlayerAdded)
Players.PlayerRemoving:Connect(onPlayerRemoving)
for _, player in Players:GetPlayers() do
	task.spawn(onPlayerAdded, player)
end

game:BindToClose(function()
	local pending = 0
	for player in profiles do
		pending += 1
		task.spawn(function()
			saveProfile(player)
			pending -= 1
		end)
	end
	while pending > 0 do
		task.wait()
	end
end)

task.spawn(function()
	while true do
		task.wait(AUTOSAVE_INTERVAL)
		for player in dirty do
			task.spawn(saveProfile, player)
		end
	end
end)
