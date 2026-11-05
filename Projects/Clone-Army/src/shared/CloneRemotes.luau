--!strict
--[[
	CloneRemotes (ReplicatedStorage)
	Registry of every remote Clone Army uses. Server creates them in Init(); clients wait in Start().
	Standards: System/Luau-Architecture §1.6, System/Security-Standards §1–§2 (payloads below are the
	EXPECTED shapes only; the server type-checks every argument as `unknown`).

	Tap         RemoteEvent  Client -> Server  ()             intent only; server rate-limits (token bucket)
	CloneState  RemoteEvent  Server -> Client  (CloneState)   display copy, own player only, never trusted back
	LaneState   RemoteEvent  Server -> Client  (LaneState)    lane progress + coins, own player only
	(Breaking a wall has no remote: LaneService checks each player's distance to their next wall.)
	PetsChanged RemoteEvent    Server -> Client  (PetInventory) after every hatch / equip, own player only
	EquipPet    RemoteFunction Client -> Server  (petId: string, equip: boolean) -> (ok: boolean, message: string)
	EquipBest   RemoteFunction Client -> Server  () -> (ok: boolean, message: string)
	DeletePet   RemoteFunction Client -> Server  (petId: string) -> (ok: boolean, message: string)   unequipped pets only
	(Hatching has no remote: each egg stand's ProximityPrompt.Triggered fires on the server.)
	Rebirth     RemoteFunction Client -> Server  () -> (ok: boolean, message: string)
	GetPets     RemoteFunction Client -> Server  () -> PetInventory?   initial pull (read-only)
	GetRaidTargets RemoteFunction Client -> Server () -> RaidBoard?   read-only
	Raid        RemoteFunction Client -> Server  (targetUserId: number, percent: number, loot: "coins"|"egg")
	                                             -> (ok: boolean, message: string, result: RaidResult?)
	RaidNotice  RemoteEvent    Server -> Client  (RaidNotice)   to the defender after a raid on them
	RaidFx      RemoteEvent    Server -> ALL     ({ attacker, target, won, sent })   cinematic only (RaidFxController)
	ClaimDaily  RemoteFunction Client -> Server  () -> (ok, message)   daily streak reward
	RedeemCode  RemoteFunction Client -> Server  (code: string) -> (ok, message)   code list is server-only
	Player attributes: DailyReady (bool), DailyDay (streak day) (RewardService)
	DevGrant    RemoteFunction Client -> Server  (key: string) -> (ok, message)   STUDIO ONLY (never created live)
	(Purchases use MarketplaceService prompts; grants come only from ProcessReceipt /
	 PromptGamePassPurchaseFinished. Owned passes are mirrored as "Pass_<key>" player attributes.)
	Player attributes (server-set display copies, always current; read once in Start):
	  Clones, Rate, TapValue, Rebirths (CloneService) · Coins, Zone, WallsBroken (LaneService)
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local FOLDER_NAME = "CloneNet" -- must differ from this ModuleScript's name
local TIMEOUT = 10

export type CloneState = {
	clones: number, -- server total (may be fractional; display floors it)
	rate: number, -- clones per second
	tapValue: number,
	rebirths: number,
}

export type LaneState = {
	coins: number,
	zone: number,
	wallsBroken: number,
	broke: { zone: number, wall: number, coins: number }?, -- set on the push right after a break
}

export type PetEntry = { id: string, zone: number, rarity: string, name: string, bonus: number }
export type VaultEntry = { zone: number, name: string, readyIn: number } -- seconds until it hatches
export type PetInventory = {
	pets: { PetEntry },
	equipped: { string },
	slots: number,
	maxOwned: number,
	vault: { VaultEntry },
	vaultSlots: number,
	hatched: PetEntry?, -- set on the push right after a hatch
	message: string?, -- hatch refusal reason ("Need 💰 100", ...)
}

export type RaidTarget = {
	userId: number,
	name: string,
	clones: number,
	coins: number,
	vaultEggs: number,
	shieldLeft: number, -- seconds
	cooldownLeft: number, -- seconds until you may raid this target again
	bracket: string, -- "ok" | "weak" | "strong"
}
export type RaidBoard = {
	targets: { RaidTarget },
	clones: number, -- your clones
	shieldLeft: number, -- your shield (attacking drops it)
	cooldownLeft: number, -- your raid cooldown
}
export type RaidResult = {
	won: boolean,
	chance: number,
	lost: number, -- clones lost
	coins: number, -- coins stolen
	eggZone: number?, -- zone of the stolen egg
}
export type RaidNotice = { attacker: string, won: boolean, coins: number, eggZone: number? }

export type EventName = "Tap" | "CloneState" | "LaneState" | "PetsChanged" | "RaidNotice" | "RaidFx"
export type FunctionName = "EquipPet" | "EquipBest" | "Rebirth" | "GetPets" | "GetRaidTargets" | "Raid" | "DevGrant" | "DeletePet" | "ClaimDaily" | "RedeemCode"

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
function Remotes.createEvent(name: EventName): RemoteEvent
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

-- SERVER. Idempotent, does not yield.
function Remotes.createFunction(name: FunctionName): RemoteFunction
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
function Remotes.waitFor(name: EventName): RemoteEvent?
	local f = ReplicatedStorage:WaitForChild(FOLDER_NAME, TIMEOUT)
	local r = if f then f:WaitForChild(name, TIMEOUT) else nil
	return if r and r:IsA("RemoteEvent") then r else nil
end

-- CLIENT. Yields up to TIMEOUT seconds; nil if missing.
function Remotes.waitForFunction(name: FunctionName): RemoteFunction?
	local f = ReplicatedStorage:WaitForChild(FOLDER_NAME, TIMEOUT)
	local r = if f then f:WaitForChild(name, TIMEOUT) else nil
	return if r and r:IsA("RemoteFunction") then r else nil
end

return table.freeze(Remotes)
