--!strict
--[[
	DroneService (ServerScriptService.Services)
	Mining Drones: the pet / gacha system.
	  Hatch    Drone Pod ProximityPrompt (server-side Triggered, so the engine already checked the
	           player is in range) -> HATCH_COST Currency -> one weighted-random drone.
	  Equip    EquipDrone(droneId, equip) -> (success, message); at most MAX_EQUIPPED.
	  Boosts   DroneConfig.computeBoosts(equipped) -> DropperService:SetDroneBoosts (absolute values).
	  Salvage  SalvageDrones({ id }) -> (success, message): unequipped drones only, all-or-nothing,
	           pays DroneConfig.scrapYield(rarity) Scrap each; drones are deleted.
	  Level    LevelUpDrone(id) -> (success, message): Scrap cost from DroneConfig.levelCost, max level 5.
	           Equipped drones may be levelled (their boost updates at once); only salvage needs unequipped.
	  Sync     DronesChanged pushes the full inventory to that player after every change;
	           GetDrones answers the first fetch. Player attribute "EquippedDrones" ("Welder,Scrapper")
	           replicates to everyone so all clients can draw everyone's followers.

	Profile (DataService, DATA_VERSION 6): drones { [id] = { rarity, hatchedAt, level } },
	equippedDrones { id }, scrap. RebirthService never touches any of them.

	RNG seed strategy: ONE Random.new() per server, created without a seed, so the engine seeds it
	from its own entropy. Rolls are unpredictable to clients (they never see the generator or its
	seed) and independent between servers. DroneConfig.rollFromUnit is the pure mapping, so tests use
	fixed values or Random.new(seed) for reproducible distribution checks.

	Race safety / exploits:
	  - Every mutation checks and applies in one block with no yield (Luau runs one thread at a time),
	    so two requests can never both pass a check against the same Scrap or the same drone.
	  - A per-player busy flag wraps salvage / level-up as a second guard if a yield is ever added,
	    plus per-player cooldowns on every remote (NET_102 logged once per player).
	  - Salvage validates the WHOLE batch before touching anything: an array of 1..MAX_SALVAGE_BATCH
	    strings, no duplicate ids (double pay), every id owned and not equipped. One bad id rejects all.
	  - Rarity, Scrap yield, cost and level are always read from the profile + DroneConfig; the client
	    sends ids only. The DataStore save is spawned after the change (SaveSoon, coalesced).

	Standards: System/Security-Standards (remote args typed unknown; type, length, ownership, cap and
	duplicate checks; cooldowns; NET_101/NET_102 logged), System/DataStore-Protocol (only DataService
	saves), System/Memory-Management (per-player tables cleared on PlayerRemoving; prompts owned by
	the Maid), System/Luau-Architecture (Init creates remotes, Start connects).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local CollectionService = game:GetService("CollectionService")
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local DroneConfig = require(ReplicatedStorage:WaitForChild("DroneConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local DataService = require(script.Parent:WaitForChild("DataService"))
local DropperService = require(script.Parent:WaitForChild("DropperService"))

local log = Logger.new("DroneService")

local STATE_COOLDOWN = 0.25 -- GetDrones requests per player

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Fields = {
	_maid: Maid.Maid,
	_rng: Random,
	_lastHatch: { [Player]: number },
	_lastEquip: { [Player]: number },
	_lastState: { [Player]: number },
	_warned: { [Player]: boolean }, -- rate-limit warning logged once per player
	_lastAction: { [Player]: number }, -- salvage / level-up cooldown
	_busy: { [Player]: boolean }, -- salvage / level-up in progress
	_salvageRemote: RemoteFunction?,
	_levelRemote: RemoteFunction?,
	_equipRemote: RemoteFunction?,
	_stateRemote: RemoteFunction?,
	_changedRemote: RemoteEvent?,
}

local DroneService = {}
DroneService.__index = DroneService

export type DroneService = typeof(setmetatable({} :: Fields, DroneService))

function DroneService.new(): DroneService
	local self: Fields = {
		_maid = Maid.new(),
		_rng = Random.new(), -- engine-seeded; see header
		_lastHatch = {},
		_lastEquip = {},
		_lastState = {},
		_warned = {},
		_lastAction = {},
		_busy = {},
		_salvageRemote = nil,
		_levelRemote = nil,
		_equipRemote = nil,
		_stateRemote = nil,
		_changedRemote = nil,
	}
	return setmetatable(self, DroneService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function DroneService.Init(self: DroneService)
	self._equipRemote = Remotes.createFunction("EquipDrone")
	self._stateRemote = Remotes.createFunction("GetDrones")
	self._salvageRemote = Remotes.createFunction("SalvageDrones")
	self._levelRemote = Remotes.createFunction("LevelUpDrone")
	self._changedRemote = Remotes.createEvent("DronesChanged")

	DataService:OnProfileLoaded(function(player: Player, profile: DataService.Profile)
		self:_apply(player, profile)
	end)
end

function DroneService.Start(self: DroneService)
	local equipRemote = self._equipRemote :: RemoteFunction
	local stateRemote = self._stateRemote :: RemoteFunction

	equipRemote.OnServerInvoke = function(player: Player, droneId: unknown, equip: unknown): (boolean, string)
		return self:_onEquipRequest(player, droneId, equip)
	end
	stateRemote.OnServerInvoke = function(player: Player): Remotes.DroneInventory?
		local clock = os.clock()
		if clock - (self._lastState[player] or 0) < STATE_COOLDOWN then
			return nil
		end
		self._lastState[player] = clock
		return self:GetInventory(player)
	end
	local salvageRemote = self._salvageRemote :: RemoteFunction
	local levelRemote = self._levelRemote :: RemoteFunction
	salvageRemote.OnServerInvoke = function(player: Player, ids: unknown): (boolean, string)
		return self:_onSalvageRequest(player, ids)
	end
	levelRemote.OnServerInvoke = function(player: Player, droneId: unknown): (boolean, string)
		return self:_onLevelRequest(player, droneId)
	end

	self._maid:Give(function()
		local closed = function(): (boolean, string)
			return false, "Drones closed"
		end
		equipRemote.OnServerInvoke = closed
		salvageRemote.OnServerInvoke = closed
		levelRemote.OnServerInvoke = closed
		stateRemote.OnServerInvoke = function(): nil
			return nil
		end
	end)

	-- Every tagged pod (now and streamed/added later) gets a server-side prompt.
	for _, pod in CollectionService:GetTagged(DroneConfig.POD_TAG) do
		self:_setupPod(pod)
	end
	self._maid:Give(CollectionService:GetInstanceAddedSignal(DroneConfig.POD_TAG):Connect(function(pod: Instance)
		self:_setupPod(pod)
	end))

	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._lastHatch[player] = nil
		self._lastEquip[player] = nil
		self._lastState[player] = nil
		self._warned[player] = nil
		self._lastAction[player] = nil
		self._busy[player] = nil
	end))
end

function DroneService.Destroy(self: DroneService)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Charges HATCH_COST and adds one random drone. Result also pushed to the client (DronesChanged).
-- `rng` is for tests only; live hatches use the service's engine-seeded Random.
function DroneService.Hatch(self: DroneService, player: Player, rng: Random?): (boolean, string, Remotes.DroneRecord?)
	local clock = os.clock()
	if clock - (self._lastHatch[player] or 0) < DroneConfig.HATCH_COOLDOWN then
		return false, "Slow down"
	end
	self._lastHatch[player] = clock

	-- BEGIN atomic block: no yields between the checks and the write.
	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Still loading"
	end
	local owned = 0
	for _ in profile.drones do
		owned += 1
	end
	if owned >= DroneConfig.MAX_OWNED then
		return self:_refuse(player, "Drone hangar full")
	end
	if profile.currency < DroneConfig.HATCH_COST then
		return self:_refuse(player, `Need {Config.formatNumber(DroneConfig.HATCH_COST)} Currency`)
	end
	profile.currency -= DroneConfig.HATCH_COST
	local rarity = DroneConfig.roll(rng or self._rng)
	local id = HttpService:GenerateGUID(false)
	local hatchedAt = os.time()
	profile.drones[id] = { rarity = rarity, hatchedAt = hatchedAt, level = 1 }
	-- END atomic block.

	DropperService:MarkDirty(player) -- Currency leaderstat
	DataService:SaveSoon(player)
	local record: Remotes.DroneRecord = { id = id, rarity = rarity, hatchedAt = hatchedAt, level = 1 }
	self:_push(player, profile, record, nil)
	log:Info("Hatch", `Hatched {rarity}`, nil, { userId = player.UserId })
	return true, `Hatched a {DroneConfig.get(rarity).name}!`, record
end

-- Equips (equip = true) or unequips one owned drone. All checks server-side.
function DroneService.SetEquipped(self: DroneService, player: Player, droneId: string, equip: boolean): (boolean, string)
	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Still loading"
	end
	local record = profile.drones[droneId]
	if not record then
		log:Warn("SetEquipped", "Equip request for a drone the player does not own", "NET_101", { userId = player.UserId })
		return false, "You don't own that drone"
	end
	local equipped = profile.equippedDrones
	local index = table.find(equipped, droneId)
	if equip then
		if index then
			return false, "Already equipped"
		end
		if #equipped >= DroneConfig.MAX_EQUIPPED then
			return false, `Max {DroneConfig.MAX_EQUIPPED} drones equipped`
		end
		table.insert(equipped, droneId)
	else
		if not index then
			return false, "Not equipped"
		end
		table.remove(equipped, index)
	end

	self:_apply(player, profile)
	self:_push(player, profile, nil, nil)
	local name = DroneConfig.get(record.rarity).name
	return true, if equip then `{name} equipped` else `{name} unequipped`
end

-- The player's drones, oldest first, as a fresh payload.
function DroneService.GetInventory(_self: DroneService, player: Player): Remotes.DroneInventory?
	local profile = DataService:GetProfile(player)
	if not profile then
		return nil
	end
	local list: { Remotes.DroneRecord } = {}
	for id, rec in profile.drones do
		table.insert(list, { id = id, rarity = rec.rarity, hatchedAt = rec.hatchedAt, level = rec.level })
	end
	table.sort(list, function(a, b)
		return a.hatchedAt < b.hatchedAt
	end)
	return { drones = list, equipped = table.clone(profile.equippedDrones), scrap = profile.scrap }
end

-- Stat helper: equipped rarities and their levels, in slot order (parallel arrays).
local function equippedStats(profile: DataService.Profile): ({ DroneConfig.Rarity }, { number })
	local rarities: { DroneConfig.Rarity } = {}
	local levels: { number } = {}
	for _, id in profile.equippedDrones do
		local rec = profile.drones[id]
		if rec then
			table.insert(rarities, rec.rarity)
			table.insert(levels, rec.level)
		end
	end
	return rarities, levels
end

-- Current equipped boosts, levels included (for other services / tests).
function DroneService.GetBoosts(_self: DroneService, player: Player): DroneConfig.Boosts
	local profile = DataService:GetProfile(player)
	if not profile then
		return { ore = 0, speed = 0 }
	end
	return DroneConfig.computeBoosts(equippedStats(profile))
end

-- Deletes every drone in `ids` and pays their Scrap. All-or-nothing: the whole batch is
-- validated first, so one bad id (unknown, equipped, duplicate) changes nothing.
function DroneService.Salvage(self: DroneService, player: Player, ids: { string }): (boolean, string)
	if self._busy[player] then
		return false, "Busy"
	end
	self._busy[player] = true

	-- BEGIN atomic block (no yields).
	local profile = DataService:GetProfile(player)
	if not profile then
		self._busy[player] = nil
		return false, "Still loading"
	end
	local seen: { [string]: boolean } = {}
	local total = 0
	for _, id in ids do
		local rec = profile.drones[id]
		local reason = if seen[id]
			then "Duplicate drone in request"
			elseif not rec then "You don't own that drone"
			elseif table.find(profile.equippedDrones, id) then "Unequip drones before salvaging"
			else nil
		if reason then
			self._busy[player] = nil
			if reason ~= "Unequip drones before salvaging" then
				log:Warn("Salvage", `Rejected salvage: {reason}`, "NET_101", { userId = player.UserId })
			end
			return false, reason
		end
		seen[id] = true
		total += DroneConfig.scrapYield((rec :: DataService.StoredDrone).rarity)
	end
	for _, id in ids do
		profile.drones[id] = nil
	end
	profile.scrap += total
	-- END atomic block.
	self._busy[player] = nil

	self:_push(player, profile, nil, nil)
	DataService:SaveSoon(player)
	log:Info("Salvage", `Salvaged {#ids} drones for {total} Scrap`, nil, { userId = player.UserId })
	return true, `Salvaged {#ids} drone{if #ids == 1 then "" else "s"} for {total} Scrap`
end

-- Spends Scrap to raise one owned drone's level by 1 (max DroneConfig.MAX_LEVEL).
function DroneService.LevelUp(self: DroneService, player: Player, droneId: string): (boolean, string)
	if self._busy[player] then
		return false, "Busy"
	end
	self._busy[player] = true

	-- BEGIN atomic block (no yields).
	local profile = DataService:GetProfile(player)
	local rec = if profile then profile.drones[droneId] else nil
	local function fail(message: string): (boolean, string)
		self._busy[player] = nil
		return false, message
	end
	if not profile then
		return fail("Still loading")
	end
	if not rec then
		log:Warn("LevelUp", "Level-up request for a drone the player does not own", "NET_101", { userId = player.UserId })
		return fail("You don't own that drone")
	end
	local cost = DroneConfig.levelCost(rec.rarity, rec.level)
	if cost == nil then
		return fail("Max level")
	end
	if profile.scrap < cost then
		return fail(`Need {cost} Scrap`)
	end
	profile.scrap -= cost
	rec.level += 1
	-- END atomic block.
	self._busy[player] = nil

	if table.find(profile.equippedDrones, droneId) then
		self:_apply(player, profile) -- boost changes now
	end
	self:_push(player, profile, nil, nil)
	DataService:SaveSoon(player)
	return true, `{DroneConfig.get(rec.rarity).name} is now Lv {rec.level}`
end

--------------------------------------------------------------------------------
-- Internals
--------------------------------------------------------------------------------

-- Remote entry: rate limit, then argument types, then the real change.
function DroneService._onEquipRequest(self: DroneService, player: Player, droneId: unknown, equip: unknown): (boolean, string)
	local clock = os.clock()
	if clock - (self._lastEquip[player] or 0) < DroneConfig.EQUIP_COOLDOWN then
		if not self._warned[player] then
			self._warned[player] = true
			log:Warn("_onEquipRequest", "Equip rate limit hit", "NET_102", { userId = player.UserId })
		end
		return false, "Slow down"
	end
	self._lastEquip[player] = clock

	if
		typeof(droneId) ~= "string"
		or #droneId == 0
		or #droneId > DroneConfig.MAX_ID_LENGTH
		or typeof(equip) ~= "boolean"
	then
		log:Warn("_onEquipRequest", "Rejected malformed equip request", "NET_101", { userId = player.UserId })
		return false, "Invalid request"
	end
	return self:SetEquipped(player, droneId :: string, equip :: boolean)
end

-- Cooldown shared by salvage and level-up. True = allowed.
function DroneService._actionAllowed(self: DroneService, player: Player): boolean
	local clock = os.clock()
	if clock - (self._lastAction[player] or 0) < DroneConfig.ACTION_COOLDOWN then
		if not self._warned[player] then
			self._warned[player] = true
			log:Warn("_actionAllowed", "Drone action rate limit hit", "NET_102", { userId = player.UserId })
		end
		return false
	end
	self._lastAction[player] = clock
	return true
end

-- Remote entry: rate limit, then the payload must be a plain array of 1..MAX_SALVAGE_BATCH id strings.
function DroneService._onSalvageRequest(self: DroneService, player: Player, ids: unknown): (boolean, string)
	if not self:_actionAllowed(player) then
		return false, "Slow down"
	end
	if typeof(ids) ~= "table" then
		log:Warn("_onSalvageRequest", "Rejected malformed salvage request", "NET_101", { userId = player.UserId })
		return false, "Invalid request"
	end
	local raw = ids :: { [any]: any }
	local n = #raw
	local keys = 0
	for _ in raw do
		keys += 1
	end
	if n == 0 or n > DroneConfig.MAX_SALVAGE_BATCH or keys ~= n then -- empty, too big, or not a pure array
		log:Warn("_onSalvageRequest", "Rejected malformed salvage request", "NET_101", { userId = player.UserId })
		return false, "Invalid request"
	end
	local list: { string } = table.create(n)
	for i = 1, n do
		local id = raw[i]
		if typeof(id) ~= "string" or #id == 0 or #id > DroneConfig.MAX_ID_LENGTH then
			log:Warn("_onSalvageRequest", "Rejected malformed salvage id", "NET_101", { userId = player.UserId })
			return false, "Invalid request"
		end
		list[i] = id
	end
	return self:Salvage(player, list)
end

function DroneService._onLevelRequest(self: DroneService, player: Player, droneId: unknown): (boolean, string)
	if not self:_actionAllowed(player) then
		return false, "Slow down"
	end
	if typeof(droneId) ~= "string" or #droneId == 0 or #droneId > DroneConfig.MAX_ID_LENGTH then
		log:Warn("_onLevelRequest", "Rejected malformed level-up request", "NET_101", { userId = player.UserId })
		return false, "Invalid request"
	end
	return self:LevelUp(player, droneId)
end

-- Boosts + replicated look. Absolute values every time, so it is safe to call repeatedly.
function DroneService._apply(_self: DroneService, player: Player, profile: DataService.Profile)
	local rarities, levels = equippedStats(profile)
	DropperService:SetDroneBoosts(player, DroneConfig.computeBoosts(rarities, levels))
	player:SetAttribute("EquippedDrones", table.concat(rarities, ",")) -- followers, for every client
end

function DroneService._push(
	self: DroneService,
	player: Player,
	_profile: DataService.Profile,
	hatched: Remotes.DroneRecord?,
	message: string?
)
	local remote = self._changedRemote
	local payload = self:GetInventory(player)
	if remote and payload then
		payload.hatched = hatched
		payload.message = message
		remote:FireClient(player, payload)
	end
end

-- A refused hatch still tells the client why (the prompt has no return value).
function DroneService._refuse(self: DroneService, player: Player, message: string): (boolean, string)
	local profile = DataService:GetProfile(player)
	if profile then
		self:_push(player, profile, nil, message)
	end
	return false, message
end

function DroneService._setupPod(self: DroneService, pod: Instance)
	if not pod:IsA("BasePart") or pod:FindFirstChild("HatchPrompt") then
		return
	end
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "HatchPrompt"
	prompt.ActionText = "Hatch Drone"
	prompt.ObjectText = `Drone Pod ($ {Config.formatNumber(DroneConfig.HATCH_COST)})`
	prompt.HoldDuration = 0.5 -- a short hold: no accidental 50K spends
	prompt.MaxActivationDistance = 12
	prompt.RequiresLineOfSight = false
	prompt.Parent = pod
	self._maid:Give(prompt)
	self._maid:Give(prompt.Triggered:Connect(function(player: Player)
		self:Hatch(player)
	end))
end

return DroneService.new()
