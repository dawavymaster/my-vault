--!strict
--[[
	DropperRemotes (ReplicatedStorage)
	Registry of every remote the dropper game uses. Server creates them in Init(); clients wait for them in Start().
	Standards: System/Luau-Architecture §1.6 (one registry), System/Security-Standards (payloads are the
	EXPECTED shapes only: the server still type-checks every argument as `unknown`).

	BuyUpgrade   RemoteFunction  Client -> Server  (id: UpgradeId) -> BuyResult
	BallsSpawned RemoteEvent     Server -> Client  (batch: { BallSpawn })   visuals only, never trusted back
	PurchaseDrillSlot RemoteFunction Client -> Server (slotIndex: number) -> BuyResult
	HeatOre      RemoteEvent     Client -> Server  (dropId: string)  Overcharge Laser hit, max 5/s; LaserService validates
	OreOvercharged RemoteEvent   Server -> Client  (dropId: string)  an ore hit 25 stacks; broadcast to all clients (visual)
	OreRouted    RemoteEvent     Server -> Client  (batch: { OreRoute })    splitter output, visuals only
	Overclock    RemoteEvent     Client -> Server  (holding: boolean)       intent only; HeatService owns all heat math
	PurchaseResearchNode RemoteFunction Client -> Server (nodeId: string) -> (success: boolean, message: string)
	GetResearchTree      RemoteFunction Client -> Server () -> ResearchTreeState?   display copy of server state
	Rebirth              RemoteFunction Client -> Server () -> (success: boolean, message: string)
	EquipDrone           RemoteFunction Client -> Server (droneId: string, equip: boolean) -> (success, message)
	GetDrones            RemoteFunction Client -> Server () -> DroneInventory?
	SalvageDrones        RemoteFunction Client -> Server (droneIds: { string }) -> (success, message)
	LevelUpDrone         RemoteFunction Client -> Server (droneId: string) -> (success, message)
	DronesChanged        RemoteEvent    Server -> Client (DroneInventory)  after every hatch / equip (own player only)
	(Hatching has no remote: the Drone Pod's ProximityPrompt.Triggered fires on the server.)
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local FOLDER_NAME = "DropperNet" -- must differ from this ModuleScript's name (both live in ReplicatedStorage)
local TIMEOUT = 10

export type BuyResult = { ok: boolean, message: string }

-- One ball as the client needs it. Times are server time (workspace:GetServerTimeNow()).
export type BallSpawn = {
	plot: string, -- plot Model name
	slot: number, -- drill slot it dropped from (1 = main drill over BeltStart)
	id: string, -- DropID: the laser targets this; unique per server (OrePool id)
	spawnAt: number, -- leaves the slot's DropPoint (lands FALL_TIME later on its rail / the belt)
	entryAt: number, -- lands on BeltStart
	arriveAt: number, -- reaches BeltEnd and is collected
	value: number,
}

-- One ore leaving the splitter. Times are server time.
export type OreRoute = {
	plot: string,
	tier: number,
	path: "A" | "B", -- A: Cargo Pod (Credits), B: Research Terminal (Research Data)
	amount: number, -- the reward that lands on arrival (Credits or Research Data)
	startAt: number, -- leaves the belt end / forge output
	deliverAt: number, -- reaches the pod or terminal
}

-- Research Tech Tree as the server sees it for one player (ResearchService.GetTreeState).
export type ResearchNodeState = "Owned" | "Purchasable" | "Unaffordable" | "Locked"
export type ResearchTreeState = { research: number, nodes: { [string]: ResearchNodeState } }

-- A player's drones as the server sees them. Sent only to that player.
export type DroneRecord = { id: string, rarity: string, hatchedAt: number, level: number }
export type DroneInventory = {
	drones: { DroneRecord },
	scrap: number, -- Scrap balance (server value)
	equipped: { string }, -- drone ids, at most DroneConfig.MAX_EQUIPPED
	hatched: DroneRecord?, -- set on the push right after a hatch
	message: string?, -- hatch refusal reason ("Need 50K Currency", ...)
}

export type RemoteName =
	"BuyUpgrade"
	| "BallsSpawned"
	| "OreRouted"
	| "Overclock"
	| "PurchaseResearchNode"
	| "GetResearchTree"
	| "Rebirth"
	| "EquipDrone"
	| "GetDrones"
	| "SalvageDrones"
	| "LevelUpDrone"
	| "PurchaseDrillSlot"
	| "HeatOre"
	| "OreOvercharged"
	| "DronesChanged"

local Remotes = {}

local function folder(): Folder
	local existing = ReplicatedStorage:FindFirstChild(FOLDER_NAME)
	if existing and existing:IsA("Folder") then
		return existing
	end
	local f = Instance.new("Folder")
	f.Name = FOLDER_NAME
	f.Parent = ReplicatedStorage
	return f
end

-- SERVER. Idempotent, does not yield.
function Remotes.createBuyUpgrade(): RemoteFunction
	local f = folder()
	local existing = f:FindFirstChild("BuyUpgrade")
	if existing and existing:IsA("RemoteFunction") then
		return existing
	end
	local r = Instance.new("RemoteFunction")
	r.Name = "BuyUpgrade"
	r.Parent = f
	return r
end

-- SERVER. Idempotent, does not yield.
function Remotes.createBallsSpawned(): RemoteEvent
	local f = folder()
	local existing = f:FindFirstChild("BallsSpawned")
	if existing and existing:IsA("RemoteEvent") then
		return existing
	end
	local r = Instance.new("RemoteEvent")
	r.Name = "BallsSpawned"
	r.Parent = f
	return r
end

-- SERVER. Idempotent, does not yield. For OreRouted and Overclock.
function Remotes.createEvent(
	name: "OreRouted" | "Overclock" | "DronesChanged" | "HeatOre" | "OreOvercharged"
): RemoteEvent
	local f = folder()
	local existing = f:FindFirstChild(name)
	if existing and existing:IsA("RemoteEvent") then
		return existing
	end
	local r = Instance.new("RemoteEvent")
	r.Name = name
	r.Parent = f
	return r
end

-- SERVER. Idempotent, does not yield. For the Research Tech Tree.
function Remotes.createFunction(
	name: "PurchaseResearchNode"
		| "GetResearchTree"
		| "Rebirth"
		| "EquipDrone"
		| "GetDrones"
		| "SalvageDrones"
		| "LevelUpDrone"
		| "PurchaseDrillSlot"
): RemoteFunction
	local f = folder()
	local existing = f:FindFirstChild(name)
	if existing and existing:IsA("RemoteFunction") then
		return existing
	end
	local r = Instance.new("RemoteFunction")
	r.Name = name
	r.Parent = f
	return r
end

-- CLIENT. Yields up to TIMEOUT seconds; nil if missing.
function Remotes.waitFor(name: RemoteName): Instance?
	local f = ReplicatedStorage:WaitForChild(FOLDER_NAME, TIMEOUT)
	return if f then f:WaitForChild(name, TIMEOUT) else nil
end

return table.freeze(Remotes)
