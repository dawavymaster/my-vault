--!strict
--[[
	DroneService (ServerScriptService.Services)
	Mining Drones: the pet / gacha system.
	  Hatch    Drone Pod ProximityPrompt (server-side Triggered, so the engine already checked the
	           player is in range) -> HATCH_COST Currency -> one weighted-random drone.
	  Equip    EquipDrone(droneId, equip) -> (success, message); at most MAX_EQUIPPED.
	  Boosts   DroneConfig.computeBoosts(equipped) -> DropperService:SetDroneBoosts (absolute values).
	  Sync     DronesChanged pushes the full inventory to that player after every change;
	           GetDrones answers the first fetch. Player attribute "EquippedDrones" ("Welder,Scrapper")
	           replicates to everyone so all clients can draw everyone's followers.

	Profile (DataService, DATA_VERSION 5): drones { [id] = { rarity, hatchedAt } }, equippedDrones { id }.
	RebirthService never touches either, so drones persist through rebirths.

	RNG seed strategy: ONE Random.new() per server, created without a seed, so the engine seeds it
	from its own entropy. Rolls are unpredictable to clients (they never see the generator or its
	seed) and independent between servers. DroneConfig.rollFromUnit is the pure mapping, so tests use
	fixed values or Random.new(seed) for reproducible distribution checks.

	Race safety: Hatch and SetEquipped check and apply in one block with no yield (Luau runs one
	thread at a time), after a per-player cooldown. The DataStore save is spawned after the change.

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
	self._maid:Give(function()
		equipRemote.OnServerInvoke = function(): (boolean, string)
			return false, "Drones closed"
		end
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
	profile.drones[id] = { rarity = rarity, hatchedAt = hatchedAt }
	-- END atomic block.

	DropperService:MarkDirty(player) -- Currency leaderstat
	DataService:SaveSoon(player)
	local record: Remotes.DroneRecord = { id = id, rarity = rarity, hatchedAt = hatchedAt }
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
		table.insert(list, { id = id, rarity = rec.rarity, hatchedAt = rec.hatchedAt })
	end
	table.sort(list, function(a, b)
		return a.hatchedAt < b.hatchedAt
	end)
	return { drones = list, equipped = table.clone(profile.equippedDrones) }
end

-- Current equipped boosts (for other services / tests).
function DroneService.GetBoosts(_self: DroneService, player: Player): DroneConfig.Boosts
	local profile = DataService:GetProfile(player)
	if not profile then
		return { ore = 0, speed = 0 }
	end
	local rarities: { DroneConfig.Rarity } = {}
	for _, id in profile.equippedDrones do
		local rec = profile.drones[id]
		if rec then
			table.insert(rarities, rec.rarity)
		end
	end
	return DroneConfig.computeBoosts(rarities)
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

-- Boosts + replicated look. Absolute values every time, so it is safe to call repeatedly.
function DroneService._apply(_self: DroneService, player: Player, profile: DataService.Profile)
	local rarities: { DroneConfig.Rarity } = {}
	for _, id in profile.equippedDrones do
		local rec = profile.drones[id]
		if rec then
			table.insert(rarities, rec.rarity)
		end
	end
	DropperService:SetDroneBoosts(player, DroneConfig.computeBoosts(rarities))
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
