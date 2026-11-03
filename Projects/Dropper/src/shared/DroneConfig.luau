--!strict
--[[
	DroneConfig (ReplicatedStorage)
	Mining Drones (pet / gacha): rarity table, hatch odds, boosts and the boost math.
	Shared: the server APPLIES these numbers (DroneService, DropperService); the client only
	READS them to draw the inventory and the followers. Pure functions only; nothing to clean up.

	Boost math (the only place it lives; DropperService calls these two functions):
	  finalOreMultiplier   = 1 + sumDroneOreBonus + rebirthBonus          (all additive)
	                         rebirthBonus = DropperConfig.REBIRTH_BONUS * rebirths
	  finalSpeedMultiplier = (1 + sumDroneSpeedBonus) * overclockMultiplier
	                         drone speed bonuses add up with each other; the result multiplies
	                         the Overclock x3 (a separate, temporary system). Drop interval =
	                         dropInterval / finalSpeedMultiplier.
	  Example: Void-Walker + Plasma-Bot + Scrapper, 2 rebirths, overclock held:
	           ore   = 1 + (1.00 + 0.50 + 0.10) + 0.5 * 2 = 3.6
	           speed = (1 + 0.25) * 3 = 3.75

	Standards: System/Luau-Architecture (shared module, typed exports), System/Security-Standards
	(isRarity for untrusted values; the client never decides a roll or a boost).
]]

export type Rarity = string -- "Scrapper" | "Welder" | "PlasmaBot" | "VoidWalker"

export type RarityDef = {
	id: Rarity,
	name: string,
	weight: number, -- hatch weight; all weights sum to exactly 100 (asserted below)
	oreBonus: number, -- +ore value, additive (0.10 = +10%)
	speedBonus: number, -- +dropper speed, additive
	color: Color3,
	size: number, -- follower ball size (studs)
	glow: boolean, -- follower gets a PointLight
}

export type Boosts = { ore: number, speed: number }

-- One owned drone as stored in the profile (key = unique id) and sent to the client.
export type DroneRecord = { id: string, rarity: Rarity, hatchedAt: number }

local DroneConfig = {}

DroneConfig.HATCH_COST = 50_000 -- Currency per hatch
DroneConfig.MAX_EQUIPPED = 3
DroneConfig.MAX_OWNED = 200 -- inventory cap (also bounds the DataStore entry: ~70 bytes per drone)
DroneConfig.HATCH_COOLDOWN = 1 -- seconds between hatches per player
DroneConfig.EQUIP_COOLDOWN = 0.2 -- seconds between equip requests per player
DroneConfig.POD_TAG = "DronePod" -- CollectionService tag on every Drone Pod part
DroneConfig.MAX_ID_LENGTH = 64 -- GUIDs are 36 chars

-- Common -> rare. Display order and the roll's cumulative order.
local RARITIES: { RarityDef } = {
	{
		id = "Scrapper",
		name = "Scrapper",
		weight = 60,
		oreBonus = 0.10,
		speedBonus = 0,
		color = Color3.fromRGB(170, 170, 180),
		size = 1.2,
		glow = false,
	},
	{
		id = "Welder",
		name = "Welder",
		weight = 30,
		oreBonus = 0,
		speedBonus = 0.15,
		color = Color3.fromRGB(255, 150, 40),
		size = 1.3,
		glow = false,
	},
	{
		id = "PlasmaBot",
		name = "Plasma-Bot",
		weight = 9,
		oreBonus = 0.50,
		speedBonus = 0,
		color = Color3.fromRGB(60, 200, 255),
		size = 1.5,
		glow = true,
	},
	{
		id = "VoidWalker",
		name = "Void-Walker",
		weight = 1,
		oreBonus = 1.00,
		speedBonus = 0.25,
		color = Color3.fromRGB(190, 70, 255),
		size = 1.8,
		glow = true,
	},
}

local BY_ID: { [Rarity]: RarityDef } = {}
local ORDER: { Rarity } = {}
local totalWeight = 0
for _, def in RARITIES do
	BY_ID[def.id] = table.freeze(def)
	table.insert(ORDER, def.id)
	totalWeight += def.weight
end
assert(totalWeight == 100, `DroneConfig: rarity weights must sum to 100, got {totalWeight}`)
DroneConfig.TOTAL_WEIGHT = totalWeight

--------------------------------------------------------------------------------
-- Queries
--------------------------------------------------------------------------------

function DroneConfig.order(): { Rarity }
	return ORDER
end

function DroneConfig.get(id: Rarity): RarityDef
	local def = BY_ID[id]
	assert(def, `DroneConfig: unknown rarity '{id}'`)
	return def
end

-- Safe check for untrusted values (saved data, payloads).
function DroneConfig.isRarity(value: unknown): boolean
	return typeof(value) == "string" and BY_ID[value :: string] ~= nil
end

--------------------------------------------------------------------------------
-- Pure math (unit-tested in tests/DroneConfig.spec.luau)
--------------------------------------------------------------------------------

-- Maps a uniform number u in [0, 1) to a rarity by cumulative weight.
-- The server feeds it from its own Random; tests feed it fixed values or a seeded Random.
function DroneConfig.rollFromUnit(u: number): Rarity
	local point = math.clamp(u, 0, 1) * totalWeight
	local cumulative = 0
	for _, def in RARITIES do
		cumulative += def.weight
		if point < cumulative then
			return def.id
		end
	end
	return RARITIES[#RARITIES].id -- u == 1 edge
end

function DroneConfig.roll(rng: Random): Rarity
	return DroneConfig.rollFromUnit(rng:NextNumber())
end

-- Sum of the equipped drones' bonuses. Additive by design (3 Scrappers = +30% ore).
function DroneConfig.computeBoosts(equipped: { Rarity }): Boosts
	local ore, speed = 0, 0
	for _, rarity in equipped do
		local def = BY_ID[rarity]
		if def then
			ore += def.oreBonus
			speed += def.speedBonus
		end
	end
	return { ore = ore, speed = speed }
end

-- finalOreMultiplier = 1 + sumDroneOreBonus + rebirthBonus.
function DroneConfig.finalOreMultiplier(droneOreBonus: number, rebirthBonus: number): number
	return 1 + droneOreBonus + rebirthBonus
end

-- finalSpeedMultiplier = (1 + sumDroneSpeedBonus) * overclockMultiplier.
function DroneConfig.finalSpeedMultiplier(droneSpeedBonus: number, overclockMultiplier: number): number
	return (1 + droneSpeedBonus) * overclockMultiplier
end

-- "+10% ore", "+15% speed", "+100% ore, +25% speed".
function DroneConfig.boostText(id: Rarity): string
	local def = DroneConfig.get(id)
	local parts = {}
	if def.oreBonus > 0 then
		table.insert(parts, `+{math.round(def.oreBonus * 100)}% ore`)
	end
	if def.speedBonus > 0 then
		table.insert(parts, `+{math.round(def.speedBonus * 100)}% speed`)
	end
	return table.concat(parts, ", ")
end

return table.freeze(DroneConfig)
