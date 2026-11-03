--!strict
--[[
	DropperConfig (ReplicatedStorage)
	Single source of truth for every tunable number and every upgrade definition.
	Shared by server (authoritative math) and client (shop display, ball visuals).
	Pure functions only: no instances, no connections, nothing to clean up.

	Standards: System/Luau-Architecture (shared module, typed exports),
	System/Security-Standards (the client may READ these numbers; only the server APPLIES them).
	References: LihFolk "Pricing Curves and Upgrade Costs" (exponential cost on capped tracks),
	LihFolk "Tycoon Plots and Droppers End to End" (catalog shared with the client).

	ADDING AN UPGRADE: add an id to `UpgradeId`, a row to `UPGRADES` (and `ORDER`),
	then read its level in the stat function that it affects (see bottom of file).
]]

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

-- One of: "BallValue" | "DropperSpeed" | "ConveyorSpeed" | "MultiDrop" | "BallMultiplier".
-- Kept as `string` because strict mode widens string singletons in generic for-loops;
-- getUpgrade() asserts and isUpgradeId() checks untrusted input at runtime.
export type UpgradeId = string

-- What a player must reach before an upgrade can be bought at all.
export type Unlock =
	{ kind: "None" }
	| { kind: "UpgradeLevel", id: UpgradeId, level: number }
	| { kind: "TotalEarned", amount: number }

export type UpgradeDef = {
	id: UpgradeId,
	name: string,
	description: string,
	maxLevel: number,
	baseCost: number, -- cost of level 0 -> 1
	growth: number, -- cost = floor(baseCost * growth ^ level)
	unlock: Unlock,
}

export type Levels = { [UpgradeId]: number }

-- The numbers that drive one plot, derived from upgrade levels.
export type Stats = {
	ballValue: number, -- currency per ball
	dropInterval: number, -- seconds between drops
	beltSpeed: number, -- studs per second
	extraBallChance: number, -- 0..1, chance of one extra ball per drop
	multiplier: number, -- applied to every ball
}

--------------------------------------------------------------------------------
-- Tunables (see README "Balancing" before changing)
--------------------------------------------------------------------------------

local Config = {}

Config.STORE_NAME = "DropperData_v1"
Config.DATA_VERSION = 1
Config.PLOT_TAG = "DropperPlot" -- CollectionService tag on every plot Model

Config.BASE_DROP_INTERVAL = 2.0 -- seconds, level 0
Config.MIN_DROP_INTERVAL = 0.2 -- hard floor from the spec
Config.DROP_INTERVAL_FACTOR = 0.9 -- interval *= 0.9 per DropperSpeed level

Config.BASE_BELT_SPEED = 4 -- studs/s, level 0
Config.BELT_SPEED_PER_LEVEL = 0.8 -- +0.8 studs/s per ConveyorSpeed level (level 20 = 20 studs/s)
Config.BALL_SPACING = 1.5 -- studs between balls on the belt: belt throughput = speed / spacing
Config.FALL_TIME = 0.6 -- seconds from DropPoint to the belt (visual + server timing)

Config.MULTI_DROP_PER_LEVEL = 0.05 -- +5% extra-ball chance per level
Config.MULTIPLIER_PER_LEVEL = 2 -- each BallMultiplier level doubles every ball

Config.STARTING_CURRENCY = 0

--------------------------------------------------------------------------------
-- Upgrade catalog
--------------------------------------------------------------------------------

-- Levels needed for the interval to reach the 0.2 s floor: ceil(log(0.2/2.0)/log(0.9)) = 22.
local DROPPER_SPEED_CAP = math.ceil(
	math.log(Config.MIN_DROP_INTERVAL / Config.BASE_DROP_INTERVAL) / math.log(Config.DROP_INTERVAL_FACTOR)
)

local UPGRADES: { [UpgradeId]: UpgradeDef } = {
	BallValue = {
		id = "BallValue",
		name = "Ball Value",
		description = "+1 value on every ball.",
		maxLevel = 50,
		baseCost = 10,
		growth = 1.15,
		unlock = { kind = "None" },
	},
	DropperSpeed = {
		id = "DropperSpeed",
		name = "Dropper Speed",
		description = "Drops balls 10% faster (min 0.2 s).",
		maxLevel = DROPPER_SPEED_CAP,
		baseCost = 25,
		growth = 1.22,
		unlock = { kind = "None" },
	},
	ConveyorSpeed = {
		id = "ConveyorSpeed",
		name = "Conveyor Speed",
		description = "Belt moves faster, so it can carry more balls per minute.",
		maxLevel = 20,
		baseCost = 15,
		growth = 1.2,
		unlock = { kind = "None" },
	},
	MultiDrop = {
		id = "MultiDrop",
		name = "Multi-Drop",
		description = "+5% chance to drop an extra ball.",
		maxLevel = 10,
		baseCost = 500,
		growth = 1.35,
		unlock = { kind = "UpgradeLevel", id = "BallValue", level = 10 },
	},
	BallMultiplier = {
		id = "BallMultiplier",
		name = "Ball Multiplier",
		description = "x2 value on every ball.",
		maxLevel = 5,
		baseCost = 100_000,
		growth = 8,
		unlock = { kind = "TotalEarned", amount = 100_000 },
	},
}

local ORDER: { UpgradeId } = { "BallValue", "DropperSpeed", "ConveyorSpeed", "MultiDrop", "BallMultiplier" }
-- Display order in the shop (a function so the element type stays `UpgradeId` across modules).
function Config.order(): { UpgradeId }
	return ORDER
end

--------------------------------------------------------------------------------
-- Catalog queries
--------------------------------------------------------------------------------

function Config.getUpgrade(id: UpgradeId): UpgradeDef
	local def = UPGRADES[id]
	assert(def, `DropperConfig: unknown upgrade '{id}'`)
	return def
end

-- Safe check for untrusted strings (remote arguments, saved data keys).
function Config.isUpgradeId(value: unknown): boolean
	return typeof(value) == "string" and UPGRADES[value :: UpgradeId] ~= nil
end

-- Cost to go from `level` to `level + 1`. nil when already at max.
function Config.costFor(id: UpgradeId, level: number): number?
	local def = Config.getUpgrade(id)
	if level >= def.maxLevel then
		return nil
	end
	return math.floor(def.baseCost * def.growth ^ level)
end

function Config.newLevels(): Levels
	local levels: Levels = {}
	for _, id in Config.order() do
		levels[id] = 0
	end
	return levels
end

-- True if the unlock requirement is met. `totalEarned` is lifetime currency.
function Config.isUnlocked(id: UpgradeId, levels: Levels, totalEarned: number): boolean
	local unlock = Config.getUpgrade(id).unlock
	if unlock.kind == "None" then
		return true
	elseif unlock.kind == "UpgradeLevel" then
		return (levels[unlock.id] or 0) >= unlock.level
	else
		return totalEarned >= unlock.amount
	end
end

-- Human-readable requirement for a locked shop row.
function Config.unlockText(id: UpgradeId): string
	local unlock = Config.getUpgrade(id).unlock
	if unlock.kind == "UpgradeLevel" then
		return `Unlocks at {Config.getUpgrade(unlock.id).name} Lv {unlock.level}`
	elseif unlock.kind == "TotalEarned" then
		return `Unlocks after earning {Config.formatNumber(unlock.amount)} total`
	end
	return ""
end

--------------------------------------------------------------------------------
-- Stats from levels (the ONLY place upgrade levels turn into gameplay numbers)
--------------------------------------------------------------------------------

local function lvl(levels: Levels, id: UpgradeId): number
	return levels[id] or 0
end

function Config.computeStats(levels: Levels): Stats
	local interval = math.max(
		Config.MIN_DROP_INTERVAL,
		Config.BASE_DROP_INTERVAL * Config.DROP_INTERVAL_FACTOR ^ lvl(levels, "DropperSpeed")
	)
	return {
		ballValue = 1 + lvl(levels, "BallValue"),
		dropInterval = interval,
		beltSpeed = Config.BASE_BELT_SPEED + Config.BELT_SPEED_PER_LEVEL * lvl(levels, "ConveyorSpeed"),
		extraBallChance = math.clamp(Config.MULTI_DROP_PER_LEVEL * lvl(levels, "MultiDrop"), 0, 1),
		multiplier = Config.MULTIPLIER_PER_LEVEL ^ lvl(levels, "BallMultiplier"),
	}
end

-- Short effect text for the shop: "now -> next".
function Config.effectText(id: UpgradeId, levels: Levels): string
	local now = Config.computeStats(levels)
	local nextLevels = table.clone(levels)
	nextLevels[id] = math.min((levels[id] or 0) + 1, Config.getUpgrade(id).maxLevel)
	local nxt = Config.computeStats(nextLevels)
	local atMax = (levels[id] or 0) >= Config.getUpgrade(id).maxLevel

	local function pair(a: string, b: string): string
		return if atMax then a else `{a} -> {b}`
	end

	if id == "BallValue" then
		return pair(`{now.ballValue}/ball`, `{nxt.ballValue}/ball`)
	elseif id == "DropperSpeed" then
		return pair(string.format("%.2fs", now.dropInterval), string.format("%.2fs", nxt.dropInterval))
	elseif id == "ConveyorSpeed" then
		return pair(string.format("%.1f st/s", now.beltSpeed), string.format("%.1f st/s", nxt.beltSpeed))
	elseif id == "MultiDrop" then
		return pair(`{math.round(now.extraBallChance * 100)}%`, `{math.round(nxt.extraBallChance * 100)}%`)
	else
		return pair(`x{now.multiplier}`, `x{nxt.multiplier}`)
	end
end

--------------------------------------------------------------------------------
-- Formatting
--------------------------------------------------------------------------------

local SUFFIXES = { "", "K", "M", "B", "T", "Qa", "Qi" }

-- 1234 -> "1.23K", 999 -> "999".
function Config.formatNumber(n: number): string
	if n < 1000 then
		return tostring(math.floor(n))
	end
	local tier = math.min(math.floor(math.log10(n) / 3), #SUFFIXES - 1)
	local scaled = n / 10 ^ (tier * 3)
	return string.format(if scaled < 10 then "%.2f%s" elseif scaled < 100 then "%.1f%s" else "%.0f%s", scaled, SUFFIXES[tier + 1])
end

return table.freeze(Config)
