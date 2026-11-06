--!strict
--[[
	PetService (ServerScriptService.Services)
	Eggs and pets. Builds one egg stand per zone (ProximityPrompt; hatching has no remote),
	rolls pets with a server Random, auto-equips into free slots, handles EquipPet / EquipBest,
	and exposes GetBonus (CloneService adds it to the spawn rate). LaneService calls GrantFreeEgg
	when an egg wall breaks.

	Standards: System/Luau-Architecture, System/Security-Standards §1–§3 (prompt + remote args
	type-checked, zone reached + coins checked, rate-limited, check + apply without yielding),
	System/Memory-Management (stands + connections in the service maid, per-player tables cleared).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))
local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local DataService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("DataService"))
local TelemetryService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("TelemetryService"))
local Entitlements = require(ServerScriptService:WaitForChild("Entitlements"))
local Shop = require(ReplicatedStorage:WaitForChild("ShopConfig"))

local log = Logger.new("PetService")

local HATCH_COOLDOWN = 0.4
local EQUIP_COOLDOWN = 0.15
local STAND_INSET = 6 -- studs from the lane's side rail
local STAND_FORWARD = 14 -- studs past the zone start
local VAULT_TICK = 1 -- seconds between incubation checks

type Fields = {
	_maid: Maid.Maid,
	_rng: Random,
	_prompts: { [ProximityPrompt]: number }, -- prompt -> zone
	_lastHatch: { [Player]: number },
	_lastEquip: { [Player]: number },
	_changed: RemoteEvent?,
	_equip: RemoteFunction?,
	_equipBest: RemoteFunction?,
	_getPets: RemoteFunction?,
	_delete: RemoteFunction?,
	_coinListeners: { (Player) -> () },
}

local PetService = {}
PetService.__index = PetService

export type PetService = typeof(setmetatable({} :: Fields, PetService))

function PetService.new(): PetService
	local self: Fields = {
		_maid = Maid.new(),
		_rng = Random.new(),
		_prompts = {},
		_lastHatch = {},
		_lastEquip = {},
		_changed = nil,
		_equip = nil,
		_equipBest = nil,
		_getPets = nil,
		_delete = nil,
		_coinListeners = {},
	}
	return setmetatable(self, PetService)
end

--------------------------------------------------------------------------------
-- Egg stands
--------------------------------------------------------------------------------

local function buildStand(zone: number, parent: Instance): ProximityPrompt
	local info = Lane.ZONES[zone]
	local perZone = Lane.WALLS_PER_ZONE * Lane.SPACING + Lane.ZONE_GAP
	local startZ = Lane.ORIGIN.Z - (zone - 1) * perZone
	local base = Vector3.new(Lane.ORIGIN.X + Lane.WIDTH / 2 - STAND_INSET, Lane.ORIGIN.Y, startZ - STAND_FORWARD)

	local model = Instance.new("Model")
	model.Name = `EggStand{zone}`

	local pedestal = Instance.new("Part")
	pedestal.Name = "Pedestal"
	pedestal.Shape = Enum.PartType.Cylinder
	pedestal.Size = Vector3.new(2, 7, 7)
	pedestal.CFrame = CFrame.new(base + Vector3.new(0, 1, 0)) * CFrame.Angles(0, 0, math.pi / 2)
	pedestal.Anchored = true
	pedestal.Material = Enum.Material.Marble
	pedestal.Color = info.color:Lerp(Color3.new(1, 1, 1), 0.5)
	pedestal.Parent = model

	local egg = Instance.new("Part")
	egg.Name = "Egg"
	egg.Size = Vector3.new(4, 5, 4)
	egg.CFrame = CFrame.new(base + Vector3.new(0, 4.6, 0))
	egg.Anchored = true
	egg.CanCollide = false
	egg.Material = Enum.Material.SmoothPlastic
	egg.Color = info.color
	local mesh = Instance.new("SpecialMesh")
	mesh.MeshType = Enum.MeshType.Sphere
	mesh.Parent = egg
	egg.Parent = model

	local sign = Instance.new("BillboardGui")
	sign.Name = "Sign"
	sign.Size = UDim2.fromOffset(300, 110)
	sign.StudsOffset = Vector3.new(0, 5, 0)
	sign.MaxDistance = 80
	local title = Instance.new("TextLabel")
	title.BackgroundTransparency = 1
	title.Size = UDim2.fromScale(1, 0.4)
	title.Font = Enum.Font.FredokaOne
	title.TextScaled = true
	title.TextColor3 = Color3.new(1, 1, 1)
	title.TextStrokeTransparency = 0
	title.Text = `{info.name} Egg · 💰 {Config.format(Pet.eggCost(zone))}`
	title.Parent = sign
	local odds = title:Clone()
	odds.Position = UDim2.fromScale(0, 0.45)
	odds.Size = UDim2.fromScale(1, 0.25)
	odds.TextColor3 = Color3.fromRGB(230, 230, 230)
	odds.Text = Pet.oddsText()
	local lucky = odds:Clone()
	lucky.Position = UDim2.fromScale(0, 0.72)
	lucky.TextColor3 = Color3.fromRGB(150, 255, 150)
	lucky.Text = `🍀 Lucky Eggs pass: {Pet.oddsText(true)}`
	lucky.Parent = sign
	odds.Parent = sign
	sign.Parent = egg

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Hatch"
	prompt.ObjectText = `{info.name} Egg (💰 {Config.format(Pet.eggCost(zone))})`
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 10
	prompt.RequiresLineOfSight = false
	prompt.KeyboardKeyCode = Enum.KeyCode.F -- E is the CLONE! tap
	prompt.Parent = egg

	model.PrimaryPart = pedestal
	model.Parent = parent
	return prompt
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function PetService.Init(self: PetService)
	self._changed = Remotes.createEvent("PetsChanged")
	self._equip = Remotes.createFunction("EquipPet")
	self._equipBest = Remotes.createFunction("EquipBest")
	self._getPets = Remotes.createFunction("GetPets")
	self._delete = Remotes.createFunction("DeletePet")

	local folder = Instance.new("Folder")
	folder.Name = "EggStands"
	for zone = 1, Lane.ZONE_COUNT do
		self._prompts[buildStand(zone, folder)] = zone
	end
	folder.Parent = workspace
	self._maid:Give(folder)

	DataService:OnProfileLoaded(function(player: Player)
		self:_push(player, nil, nil)
	end)
end

function PetService.Start(self: PetService)
	for prompt, zone in self._prompts do
		self._maid:Give(prompt.Triggered:Connect(function(player: Player)
			self:_onHatchPrompt(player, zone)
		end))
	end
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._lastHatch[player] = nil
		self._lastEquip[player] = nil
	end))

	local equip, equipBest = self._equip, self._equipBest
	if equip then
		equip.OnServerInvoke = function(player: Player, petId: unknown, want: unknown): (boolean, string)
			return self:_onEquip(player, petId, want)
		end
		self._maid:Give(function()
			(equip :: any).OnServerInvoke = nil
		end)
	end
	if equipBest then
		equipBest.OnServerInvoke = function(player: Player): (boolean, string)
			return self:_onEquipBest(player)
		end
		self._maid:Give(function()
			(equipBest :: any).OnServerInvoke = nil
		end)
	end
	-- Initial pull for controllers that connect after the first PetsChanged push. Read-only.
	local getPets = self._getPets
	if getPets then
		getPets.OnServerInvoke = function(player: Player): Remotes.PetInventory?
			local profile = DataService:GetProfile(player)
			return if profile then self:_inventory(player, profile, nil, nil) else nil
		end
		self._maid:Give(function()
			(getPets :: any).OnServerInvoke = nil
		end)
	end

	local delete = self._delete
	if delete then
		delete.OnServerInvoke = function(player: Player, petId: unknown): (boolean, string)
			return self:_onDelete(player, petId)
		end
		self._maid:Give(function()
			(delete :: any).OnServerInvoke = nil
		end)
	end

	-- Vault incubation: hatch eggs whose time has come (also covers eggs that finished offline).
	self._maid:Give(task.spawn(function()
		while true do
			task.wait(VAULT_TICK)
			for _, player in Players:GetPlayers() do
				self:_hatchReady(player)
			end
		end
	end))
end

function PetService.Destroy(self: PetService)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Hatching
--------------------------------------------------------------------------------

local function cooledDown(map: { [Player]: number }, player: Player, gap: number): boolean
	local now = os.clock()
	if now - (map[player] or -math.huge) < gap then
		return false
	end
	map[player] = now
	return true
end

function PetService._onHatchPrompt(self: PetService, player: Player, zone: number)
	if not cooledDown(self._lastHatch, player, HATCH_COOLDOWN) then
		return
	end
	local profile = DataService:GetProfile(player)
	if not profile then
		return
	end
	-- Check + apply in one non-yielding block (Security-Standards §3.4).
	if profile.zone < zone then
		self:_push(player, nil, `Reach {Lane.ZONES[zone].name} first`)
		return
	end
	local cost = Pet.eggCost(zone)
	if profile.coins < cost then
		self:_push(player, nil, `Need 💰 {Config.format(cost)}`)
		return
	end
	if self:_count(profile) >= Pet.MAX_OWNED then
		self:_push(player, nil, `Pet storage full ({Pet.MAX_OWNED})`)
		return
	end
	profile.coins -= cost
	TelemetryService:CoinSink(player, cost, `Egg{zone}`)
	self:_hatch(player, profile, zone)
	for _, listener in self._coinListeners do
		task.spawn(listener, player)
	end
end

function PetService._count(_self: PetService, profile: DataService.Profile): number
	local n = 0
	for _ in profile.pets do
		n += 1
	end
	return n
end

-- Adds one rolled pet; auto-equips it if a slot is free. Caller has already checked space / paid.
function PetService._hatch(self: PetService, player: Player, profile: DataService.Profile, zone: number)
	local rarity = Pet.roll(self._rng, Entitlements.has(player, "Lucky"))
	local id = HttpService:GenerateGUID(false)
	local record: Pet.PetRecord = { zone = zone, rarity = rarity }
	profile.pets[id] = record
	if #profile.equippedPets < self:_slots(player, profile) then
		table.insert(profile.equippedPets, id)
	end
	log:Info("hatch", "Pet hatched", nil, { userId = player.UserId, zone = zone, rarity = rarity })
	self:_push(player, id, nil)
	TelemetryService:Onboard(player, TelemetryService.STEP.FirstPet)
	DataService:SaveSoon(player)
end

--------------------------------------------------------------------------------
-- Equipping (RemoteFunctions: never trust the client)
--------------------------------------------------------------------------------

function PetService._onEquip(self: PetService, player: Player, petId: unknown, want: unknown): (boolean, string)
	if not cooledDown(self._lastEquip, player, EQUIP_COOLDOWN) then
		return false, "Slow down"
	end
	if typeof(petId) ~= "string" or #petId > Pet.MAX_ID_LENGTH or typeof(want) ~= "boolean" then
		log:Warn("equip", "Bad EquipPet args", "NET_101", { userId = player.UserId })
		return false, "Invalid request"
	end
	local profile = DataService:GetProfile(player)
	if not profile or not profile.pets[petId] then
		return false, "Unknown pet"
	end
	local index = table.find(profile.equippedPets, petId)
	if want then
		if index then
			return true, "Already equipped"
		end
		if #profile.equippedPets >= self:_slots(player, profile) then
			return false, "All slots full"
		end
		table.insert(profile.equippedPets, petId)
	else
		if not index then
			return true, "Not equipped"
		end
		table.remove(profile.equippedPets, index)
	end
	self:_push(player, nil, nil)
	return true, "OK"
end

-- Releases one unequipped pet (frees storage so stronger pets can be kept). Shares the equip
-- cooldown. Equipped pets must be unequipped first, so a misclick never drops your spawn rate.
function PetService._onDelete(self: PetService, player: Player, petId: unknown): (boolean, string)
	if not cooledDown(self._lastEquip, player, EQUIP_COOLDOWN) then
		return false, "Slow down"
	end
	if typeof(petId) ~= "string" or #petId > Pet.MAX_ID_LENGTH then
		log:Warn("delete", "Bad DeletePet args", "NET_101", { userId = player.UserId })
		return false, "Invalid request"
	end
	local profile = DataService:GetProfile(player)
	if not profile or not profile.pets[petId] then
		return false, "Unknown pet"
	end
	if table.find(profile.equippedPets, petId) then
		return false, "Unequip it first"
	end
	profile.pets[petId] = nil
	self:_push(player, nil, nil)
	DataService:SaveSoon(player)
	return true, "Pet released"
end

function PetService._onEquipBest(self: PetService, player: Player): (boolean, string)
	if not cooledDown(self._lastEquip, player, EQUIP_COOLDOWN) then
		return false, "Slow down"
	end
	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Not loaded"
	end
	profile.equippedPets = Pet.bestIds(profile.pets, self:_slots(player, profile))
	self:_push(player, nil, nil)
	return true, "OK"
end

--------------------------------------------------------------------------------
-- Display copy
--------------------------------------------------------------------------------

local function entry(id: string, rec: Pet.PetRecord): Remotes.PetEntry
	return {
		id = id,
		zone = rec.zone,
		rarity = rec.rarity,
		name = Pet.petName(Lane.ZONES[rec.zone].name, rec.rarity),
		bonus = Pet.petBonus(rec.zone, rec.rarity),
	}
end

function PetService._inventory(self: PetService, player: Player, profile: DataService.Profile, hatchedId: string?, message: string?): Remotes.PetInventory
	local list: { Remotes.PetEntry } = {}
	for id, rec in profile.pets do
		table.insert(list, entry(id, rec))
	end
	local hatchedRec = if hatchedId then profile.pets[hatchedId] else nil
	local now = os.time()
	local vault: { Remotes.VaultEntry } = {}
	for _, egg in profile.vault do
		table.insert(vault, { zone = egg.zone, name = `{Lane.ZONES[egg.zone].name} Egg`, readyIn = math.max(0, egg.readyAt - now) })
	end
	return {
		pets = list,
		equipped = table.clone(profile.equippedPets),
		slots = self:_slots(player, profile),
		maxOwned = Pet.MAX_OWNED,
		vault = vault,
		vaultSlots = self:_vaultSlots(player),
		hatched = if hatchedId and hatchedRec then entry(hatchedId, hatchedRec) else nil,
		message = message,
	}
end

function PetService._push(self: PetService, player: Player, hatchedId: string?, message: string?)
	local profile = DataService:GetProfile(player)
	local remote = self._changed
	if profile then
		-- Replicated to every client (PetView): equipped rarities in slot order, e.g. "Rare,Common".
		local rarities = {}
		for _, id in profile.equippedPets do
			local rec = profile.pets[id]
			if rec then
				table.insert(rarities, rec.rarity)
			end
		end
		player:SetAttribute("PetRarities", table.concat(rarities, ","))
	end
	if profile and remote then
		remote:FireClient(player, self:_inventory(player, profile, hatchedId, message))
	end
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Additive spawn bonus from equipped pets (0.25 = +25%).
function PetService.GetBonus(_self: PetService, player: Player): number
	local profile = DataService:GetProfile(player)
	if not profile then
		return 0
	end
	return Pet.totalBonus(profile.pets, profile.equippedPets)
end

-- Equip slots: rebirth slots + the +1 Pet Slot gamepass.
function PetService._slots(_self: PetService, player: Player, profile: DataService.Profile): number
	local extra = if Entitlements.has(player, "PetSlot") then Shop.EXTRA_PET_SLOTS else 0
	return Pet.equipSlots(profile.rebirths) + extra
end

-- Vault slots: base + the Big Vault gamepass.
function PetService._vaultSlots(_self: PetService, player: Player): number
	return Pet.VAULT_SLOTS + (if Entitlements.has(player, "BigVault") then Shop.EXTRA_VAULT_SLOTS else 0)
end

-- SHOP: adds one pet of a fixed rarity (the Exclusive product). Returns false if storage is full,
-- so ShopService can decline the receipt instead of charging for nothing.
function PetService.GrantPet(self: PetService, player: Player, zone: number, rarity: Pet.Rarity): boolean
	local profile = DataService:GetProfile(player)
	if not profile or not Pet.isRarity(rarity) or self:_count(profile) >= Pet.MAX_OWNED then
		return false
	end
	local id = HttpService:GenerateGUID(false)
	local record: Pet.PetRecord = { zone = math.clamp(zone, 1, Lane.ZONE_COUNT), rarity = rarity }
	profile.pets[id] = record
	if #profile.equippedPets < self:_slots(player, profile) then
		table.insert(profile.equippedPets, id)
	end
	log:Info("grant", "Pet granted", nil, { userId = player.UserId, zone = record.zone, rarity = rarity })
	self:_push(player, id, nil)
	return true
end

-- Has room for one more pet (ShopService checks before charging).
function PetService.HasRoom(self: PetService, player: Player): boolean
	local profile = DataService:GetProfile(player)
	return profile ~= nil and self:_count(profile) < Pet.MAX_OWNED
end

-- Re-sends the inventory (slot count can change after a rebirth).
function PetService.Refresh(self: PetService, player: Player)
	self:_push(player, nil, nil)
end

-- Called after PetService spends a player's coins (LaneService owns the coin display push).
-- Register in Init. Avoids a LaneService <-> PetService require cycle.
function PetService.OnCoinsChanged(self: PetService, callback: (Player) -> ())
	table.insert(self._coinListeners, callback)
end

-- Free egg (egg wall): goes into the vault to incubate (stealable in raids). If the vault is
-- full it hatches immediately instead; if pet storage is also full it is lost.
function PetService.GrantFreeEgg(self: PetService, player: Player, zone: number)
	local profile = DataService:GetProfile(player)
	if not profile or zone < 1 or zone > Lane.ZONE_COUNT then
		return
	end
	if #profile.vault < self:_vaultSlots(player) then
		table.insert(profile.vault, { zone = zone, readyAt = os.time() + Pet.hatchSeconds(zone) })
		self:_push(player, nil, `🥚 {Lane.ZONES[zone].name} Egg added to your vault`)
		DataService:SaveSoon(player)
		return
	end
	if self:_count(profile) >= Pet.MAX_OWNED then
		self:_push(player, nil, "Vault and pet storage full: egg lost")
		return
	end
	self:_hatch(player, profile, zone)
end

-- Hatches every vault egg whose incubation is over (oldest first). Stops if storage is full.
function PetService._hatchReady(self: PetService, player: Player)
	local profile = DataService:GetProfile(player)
	if not profile or #profile.vault == 0 then
		return
	end
	local now = os.time()
	local i = 1
	while i <= #profile.vault do
		local egg = profile.vault[i]
		if egg.readyAt <= now and self:_count(profile) < Pet.MAX_OWNED then
			table.remove(profile.vault, i)
			self:_hatch(player, profile, egg.zone)
		else
			i += 1
		end
	end
end

-- RAIDS: removes and returns the zone of the defender's most valuable vault egg (nil if empty).
-- Works on any profile-shaped table (RaidService's Studio training dummy included).
function PetService.TakeVaultEgg(_self: PetService, profile: { vault: { DataService.VaultEgg } }): number?
	local best: number? = nil
	for i, egg in profile.vault do
		if not best or egg.zone > profile.vault[best].zone then
			best = i
		end
	end
	if not best then
		return nil
	end
	local egg = table.remove(profile.vault, best)
	return if egg then egg.zone else nil
end

-- RAIDS: a stolen egg lands in the attacker's vault with a fresh incubation timer (or hatches
-- now if the vault is full).
function PetService.GiveStolenEgg(self: PetService, player: Player, zone: number)
	self:GrantFreeEgg(player, zone)
end

return PetService.new()
