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

-- One of: "BallValue" | "DropperSpeed" | "ConveyorSpeed" | "MultiDrop" | "BallMultiplier" | "CombinerForge",
-- or a Research upgrade: "OreGrade" | "HeatSinks" | "CryoVents" | "CargoContracts".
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
	pays: CostCurrency?, -- what the cost is paid in; nil = "Currency"
}

export type CostCurrency = "Currency" | "Research"

export type Levels = { [UpgradeId]: number }

-- The numbers that drive one plot, derived from upgrade levels.
export type Stats = {
	ballValue: number, -- currency per ball
	dropInterval: number, -- seconds between drops
	beltSpeed: number, -- studs per second
	extraBallChance: number, -- 0..1, chance of one extra ball per drop
	multiplier: number, -- applied to every ball
	forge: boolean, -- Combiner Forge owned: belt ores go through the merge queue
	tier2Chance: number, -- 0..1, chance a drop is already tier 2 (Ore Grade)
	heatRiseMult: number, -- multiplies HEAT_RISE_PER_SEC (Heat Sinks)
	overheatPenalty: number, -- seconds droppers stay off after overheating (Cryo Vents)
	creditMult: number, -- multiplies Path A Credits (Cargo Contracts)
	rebirthMult: number, -- permanent ore value multiplier from rebirths
}

-- Research Tech Tree (README §9). Keys are PascalCase to match the tree spec.
export type ResearchNodeId = string -- "ThermalVents" | "AutomatedCooling" | "AlloyBlueprints" | "SupernovaProtocol"
export type ResearchNode = {
	Name: string,
	Cost: number, -- Research Data (integer)
	Description: string,
	RequiredNode: ResearchNodeId?, -- prerequisite; nil = root
	-- Effects (all optional, summed over owned nodes by researchStats):
	MaxHeatBonus: number?,
	DecayRateBonus: number?, -- heat/s
	UnlocksMaxOreTier: number?, -- highest tier the forge may produce
	UnlocksRebirth: boolean?,
}
-- Derived from base config + owned nodes (never incremented), so re-applying is idempotent.
export type ResearchStats = { maxHeat: number, heatDecay: number, maxForgeTier: number, rebirth: boolean }
export type Unlocked = { [ResearchNodeId]: boolean }

-- Space Mining factory (README §8).
export type OreTier = { name: string, color: Color3, mergeBonus: number }
export type Path = "A" | "B" -- A: Cargo Pod (Credits), B: Research Terminal (Research Data)

--------------------------------------------------------------------------------
-- Tunables (see README "Balancing" before changing)
--------------------------------------------------------------------------------

local Config = {}

Config.STORE_NAME = "DropperData_v1"
Config.DATA_VERSION = 7 -- v2: + research; v3: + unlockedResearch; v4: + rebirths; v5: + drones, equippedDrones;
-- v6: + scrap, drone level (missing -> 0 / level 1); v7: + drillSlots (missing -> { 1 })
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
-- Factory tunables: Combiner Forge, Overclock & Heat, Splitter (README §8)
--------------------------------------------------------------------------------

-- Merge tier table. Two ores of tier n -> one ore of tier n + 1 worth (a + b) * ORE_TIERS[n + 1].mergeBonus,
-- so merging always beats selling both. The last tier never merges.
local ORE_TIERS: { OreTier } = {
	{ name = "Iron Ore", color = Color3.fromRGB(190, 140, 100), mergeBonus = 1 },
	{ name = "Cobalt", color = Color3.fromRGB(70, 130, 255), mergeBonus = 1.25 },
	{ name = "Titanium", color = Color3.fromRGB(220, 225, 235), mergeBonus = 1.3 },
	{ name = "Iridium", color = Color3.fromRGB(255, 200, 40), mergeBonus = 1.4 },
	{ name = "Void Crystal", color = Color3.fromRGB(190, 70, 255), mergeBonus = 1.5 },
}
Config.MAX_ORE_TIER = #ORE_TIERS

-- Combiner Forge (ForgeService)
Config.FORGE_QUEUE_CAPACITY = 64 -- ring buffer slots per plot; an ore arriving at a full queue skips the forge
Config.FORGE_MAX_WAIT = 1.5 -- seconds an ore waits for a same-tier partner before leaving unmerged
Config.FORGE_CHAIN_MERGES = true -- merged ores re-enter the queue (4 x T1 -> T3); false = straight to the splitter
Config.FORGE_BUDGET = 0.001 -- seconds of forge work per frame before the loop yields (1 ms of a 16.7 ms frame)

-- Overclock & Heat (HeatService)
Config.OVERCLOCK_MULTIPLIER = 3 -- drop speed while held (interval / 3)
Config.HEAT_MAX = 100
Config.HEAT_RISE_PER_SEC = 15 -- while overclock is held: 0 -> 100 in 6.7 s
Config.HEAT_DECAY_PER_SEC = 5 -- while released
Config.OVERHEAT_PENALTY = 30 -- seconds every dropper on the plot stays off after reaching HEAT_MAX
Config.HEAT_TICK = 0.1 -- fixed simulation step (10 Hz)
Config.OVERCLOCK_RATE = 8 -- max hold start/stop messages per second per player (token bucket)

-- Research tree (bought with Research Data; unlocked by owning the Combiner Forge)
Config.ORE_GRADE_PER_LEVEL = 0.04 -- +4% chance per level that a drop is tier 2 (max 40%)
Config.HEAT_SINK_FACTOR = 0.9 -- heat rise *= 0.9 per level (5 levels: x0.59)
Config.CRYO_VENT_SECONDS = 4 -- -4 s overheat penalty per level (5 levels: 30 s -> 10 s)
Config.CARGO_CONTRACT_PER_LEVEL = 0.1 -- +10% Path A Credits per level (10 levels: x2)

-- Overcharge Mining Laser (LaserService validates, DropperService:HeatOre applies, LaserController draws).
-- Each validated hit adds one heat stack to an ore on the belt: value = base * (1 + 0.02 * stacks), max 25.
Config.LASER_TOOL_NAME = "OverchargeLaser"
Config.LASER_TICK = 0.2 -- client send interval (5 Hz)
Config.LASER_MIN_INTERVAL = 0.18 -- server minimum between hits per player (a little under the tick for jitter)
Config.LASER_RANGE = 90 -- studs: the player must stand within this of their own conveyor
Config.LASER_MAX_STRIKES = 20 -- rate violations before one debug log line (then the counter resets)
Config.HEAT_STACK_BONUS = 0.02 -- +2% ore value per stack
Config.MAX_HEAT_STACKS = 25 -- +50% max; reaching it fires OreOvercharged
Config.MAX_DROP_ID_LENGTH = 16 -- drop ids are decimal integers as strings

-- Multi-Drill plot expansion. Each plot has 4 drill pads (DrillSlots > DrillSlot_1..4, built by
-- tools/BuildPlots). Slot 1 is free and always owned; the rest are bought in order with Currency
-- (PurchaseDrillSlot). Every owned slot drops on its own timer with the same global upgrade stats;
-- all slots share the main belt, so Conveyor Speed still caps total throughput. Reset on Rebirth.
export type DrillSlotDef = { Index: number, Cost: number, UnlockedByDefault: boolean? }
Config.DrillSlots = table.freeze({
	table.freeze({ Index = 1, Cost = 0, UnlockedByDefault = true }),
	table.freeze({ Index = 2, Cost = 15_000 }),
	table.freeze({ Index = 3, Cost = 100_000 }),
	table.freeze({ Index = 4, Cost = 500_000 }),
} :: { DrillSlotDef })
Config.MAX_DRILL_SLOTS = #Config.DrillSlots
Config.SLOT_PURCHASE_COOLDOWN = 0.5 -- seconds between drill-slot purchase requests per player

-- Rebirth (RebirthService). Needs the Supernova Protocol node + REBIRTH cost in Currency.
-- Resets Currency and every Currency-paid upgrade; keeps Research Data, research upgrades, the tech tree
-- and lifetime earnings. Reward: ore value x (1 + REBIRTH_BONUS * rebirths), forever.
Config.REBIRTH_BASE_COST = 250_000
Config.REBIRTH_COST_GROWTH = 3 -- cost = floor(base * growth ^ rebirths)
Config.REBIRTH_BONUS = 0.5 -- +50% ore value per rebirth (additive: 1 -> x1.5, 2 -> x2, ...)
Config.MAX_REBIRTHS = 1_000 -- sanity cap for saved data

-- Research Tech Tree (ResearchService). One-time nodes with prerequisites; numbers tune balance, no code changes.
Config.BASE_FORGE_MAX_TIER = 4 -- forge stops at tier 4 until Alloy Blueprints unlocks tier 5
local RESEARCH_TREE: { [ResearchNodeId]: ResearchNode } = {
	ThermalVents = {
		Name = "Thermal Vents",
		Cost = 150,
		Description = "Wider vents: the plot can hold more heat before overheating.",
		RequiredNode = nil,
		MaxHeatBonus = 50,
	},
	AutomatedCooling = {
		Name = "Automated Cooling",
		Cost = 400,
		Description = "Coolant pumps: heat drains faster when you let go.",
		RequiredNode = "ThermalVents",
		DecayRateBonus = 5,
	},
	AlloyBlueprints = {
		Name = "Alloy Blueprints",
		Cost = 1_000,
		Description = "The Combiner Forge can merge Iridium into Void Crystal.",
		RequiredNode = "AutomatedCooling",
		UnlocksMaxOreTier = 5,
	},
	SupernovaProtocol = {
		Name = "Supernova Protocol",
		Cost = 2_500,
		Description = "Unlocks Rebirth: reset the factory for permanent power.",
		RequiredNode = "AlloyBlueprints",
		UnlocksRebirth = true,
	},
}
for _, node in RESEARCH_TREE do
	table.freeze(node)
end
Config.ResearchTree = table.freeze(RESEARCH_TREE)

-- Root first (every node after its RequiredNode): display order and the order sanitize prunes in.
local RESEARCH_ORDER: { ResearchNodeId } = { "ThermalVents", "AutomatedCooling", "AlloyBlueprints", "SupernovaProtocol" }

-- Splitter (SplitterService)
Config.SPLITTER_RESEARCH_MIN_TIER = 4 -- tier >= this takes Path B (Research Terminal); lower takes Path A (Cargo Pod)
Config.RESEARCH_PER_VALUE = 0.1 -- Research Data per point of ore value on Path B (min 1 per ore)
Config.PATH_TRAVEL_TIME = 1.5 -- seconds from the splitter to the pod/terminal; the reward lands on arrival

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
	CombinerForge = {
		id = "CombinerForge",
		name = "Combiner Forge",
		description = "Merges 2 same-tier ores into 1 higher-tier ore worth more.",
		maxLevel = 1,
		baseCost = 2_500,
		growth = 1,
		unlock = { kind = "TotalEarned", amount = 1_000 },
	},

	-- Research tree: paid in Research Data (Splitter Path B), so it only opens once the Forge exists.
	OreGrade = {
		id = "OreGrade",
		name = "Ore Grade",
		description = "Research: +4% chance a drop is already tier 2.",
		maxLevel = 10,
		baseCost = 25,
		growth = 1.5,
		unlock = { kind = "UpgradeLevel", id = "CombinerForge", level = 1 },
		pays = "Research",
	},
	HeatSinks = {
		id = "HeatSinks",
		name = "Heat Sinks",
		description = "Research: Overclock heats up 10% slower.",
		maxLevel = 5,
		baseCost = 40,
		growth = 1.6,
		unlock = { kind = "UpgradeLevel", id = "CombinerForge", level = 1 },
		pays = "Research",
	},
	CryoVents = {
		id = "CryoVents",
		name = "Cryo Vents",
		description = "Research: overheat shutdown 4 s shorter.",
		maxLevel = 5,
		baseCost = 40,
		growth = 1.6,
		unlock = { kind = "UpgradeLevel", id = "CombinerForge", level = 1 },
		pays = "Research",
	},
	CargoContracts = {
		id = "CargoContracts",
		name = "Cargo Contracts",
		description = "Research: +10% Credits from the Cargo Pod.",
		maxLevel = 10,
		baseCost = 60,
		growth = 1.45,
		unlock = { kind = "UpgradeLevel", id = "CombinerForge", level = 1 },
		pays = "Research",
	},
}

local ORDER: { UpgradeId } =
	{
		"BallValue",
		"DropperSpeed",
		"ConveyorSpeed",
		"MultiDrop",
		"CombinerForge",
		"BallMultiplier",
		"OreGrade",
		"HeatSinks",
		"CryoVents",
		"CargoContracts",
	}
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

-- Currency needed for the next rebirth, given how many the player already has.
function Config.rebirthCost(rebirths: number): number
	return math.floor(Config.REBIRTH_BASE_COST * Config.REBIRTH_COST_GROWTH ^ rebirths)
end

function Config.rebirthMultiplier(rebirths: number): number
	return 1 + Config.REBIRTH_BONUS * rebirths
end

-- Final value of a heated ore. Stacks are clamped, so a bad caller can never exceed +50%.
function Config.heatedValue(baseValue: number, heatStacks: number): number
	local stacks = math.clamp(math.floor(heatStacks), 0, Config.MAX_HEAT_STACKS)
	return baseValue * (1 + Config.HEAT_STACK_BONUS * stacks)
end

-- Safe check for untrusted slot indices (remote args, saved data): an integer 1..MAX_DRILL_SLOTS.
function Config.isDrillSlotIndex(value: unknown): boolean
	if typeof(value) ~= "number" then
		return false
	end
	local n = value :: number
	return n % 1 == 0 and n >= 1 and n <= Config.MAX_DRILL_SLOTS
end

-- Owned slots for a new player and right after a Rebirth: every UnlockedByDefault slot ({ 1 }).
function Config.defaultDrillSlots(): { number }
	local owned = {}
	for _, def in Config.DrillSlots do
		if def.UnlockedByDefault then
			table.insert(owned, def.Index)
		end
	end
	return owned
end

-- 15000 -> "15,000" (prompt text; formatNumber abbreviates instead).
function Config.formatCommas(n: number): string
	local s = tostring(math.floor(n))
	local out = s:reverse():gsub("(%d%d%d)", "%1,"):reverse()
	return (out:gsub("^,", ""))
end

-- "Unlock Drill #2: $15,000", always from the config so the prompt and the server agree.
function Config.drillSlotPromptText(index: number): string
	return `Unlock Drill #{index}: $ {Config.formatCommas(Config.DrillSlots[index].Cost)}`
end

-- What an upgrade's cost is paid in.
function Config.costCurrency(id: UpgradeId): CostCurrency
	return Config.getUpgrade(id).pays or "Currency"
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

-- `rebirths` (default 0) only feeds rebirthMult; shop effect text calls this without it.
function Config.computeStats(levels: Levels, rebirths: number?): Stats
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
		forge = lvl(levels, "CombinerForge") >= 1,
		tier2Chance = math.clamp(Config.ORE_GRADE_PER_LEVEL * lvl(levels, "OreGrade"), 0, 1),
		heatRiseMult = Config.HEAT_SINK_FACTOR ^ lvl(levels, "HeatSinks"),
		overheatPenalty = math.max(1, Config.OVERHEAT_PENALTY - Config.CRYO_VENT_SECONDS * lvl(levels, "CryoVents")),
		creditMult = 1 + Config.CARGO_CONTRACT_PER_LEVEL * lvl(levels, "CargoContracts"),
		rebirthMult = Config.rebirthMultiplier(rebirths or 0),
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
	elseif id == "CombinerForge" then
		return pair(if now.forge then "On" else "Off", "On")
	elseif id == "OreGrade" then
		return pair(`{math.round(now.tier2Chance * 100)}% T2`, `{math.round(nxt.tier2Chance * 100)}% T2`)
	elseif id == "HeatSinks" then
		local function rate(s: Stats): string
			return string.format("%.1f heat/s", Config.HEAT_RISE_PER_SEC * s.heatRiseMult)
		end
		return pair(rate(now), rate(nxt))
	elseif id == "CryoVents" then
		return pair(`{now.overheatPenalty}s`, `{nxt.overheatPenalty}s`)
	elseif id == "CargoContracts" then
		return pair(string.format("x%.1f", now.creditMult), string.format("x%.1f", nxt.creditMult))
	else
		return pair(`x{now.multiplier}`, `x{nxt.multiplier}`)
	end
end

--------------------------------------------------------------------------------
-- Factory math (pure: the services own the state, these own the numbers)
--------------------------------------------------------------------------------

function Config.getOreTier(tier: number): OreTier
	local def = ORE_TIERS[tier]
	assert(def, `DropperConfig: unknown ore tier '{tier}'`)
	return def
end

-- Safe check for untrusted values: an integer tier inside the table.
function Config.isOreTier(value: unknown): boolean
	if typeof(value) ~= "number" then
		return false
	end
	local n = value :: number
	return n % 1 == 0 and n >= 1 and n <= Config.MAX_ORE_TIER
end

-- Value of the ore made from two tier-`tier` ores worth `a` and `b`. nil at the top tier (cannot merge).
function Config.mergeValue(tier: number, a: number, b: number): number?
	if tier >= Config.MAX_ORE_TIER then
		return nil
	end
	return (a + b) * Config.getOreTier(tier + 1).mergeBonus
end

function Config.splitPath(tier: number): Path
	return if tier >= Config.SPLITTER_RESEARCH_MIN_TIER then "B" else "A"
end

function Config.researchFor(value: number): number
	return math.max(1, math.floor(value * Config.RESEARCH_PER_VALUE))
end

-- One fixed step of the heat model. Returns the new heat and true when this step overheats.
-- The caller forces `holding` false while the plot is in its overheat penalty.
-- Optional per-plot values default to config: riseRate (Heat Sinks), maxHeat (Thermal Vents),
-- decayRate (Automated Cooling).
function Config.stepHeat(
	heat: number,
	holding: boolean,
	dt: number,
	riseRate: number?,
	maxHeat: number?,
	decayRate: number?
): (number, boolean)
	local cap = maxHeat or Config.HEAT_MAX
	if holding then
		local nextHeat = heat + (riseRate or Config.HEAT_RISE_PER_SEC) * dt
		if nextHeat >= cap then
			return cap, true
		end
		return nextHeat, false
	end
	return math.max(0, heat - (decayRate or Config.HEAT_DECAY_PER_SEC) * dt), false
end

--------------------------------------------------------------------------------
-- Research Tech Tree (pure)
--------------------------------------------------------------------------------

function Config.researchOrder(): { ResearchNodeId }
	return RESEARCH_ORDER
end

-- Safe check for untrusted values (remote args, saved keys).
function Config.isResearchNode(value: unknown): boolean
	return typeof(value) == "string" and RESEARCH_TREE[value :: string] ~= nil
end

function Config.getResearchNode(id: ResearchNodeId): ResearchNode
	local node = RESEARCH_TREE[id]
	assert(node, `DropperConfig: unknown research node '{id}'`)
	return node
end

-- Base config + every owned node's bonus. Pure and idempotent: call it as often as you like.
function Config.researchStats(unlocked: Unlocked): ResearchStats
	local stats: ResearchStats = {
		maxHeat = Config.HEAT_MAX,
		heatDecay = Config.HEAT_DECAY_PER_SEC,
		maxForgeTier = Config.BASE_FORGE_MAX_TIER,
		rebirth = false,
	}
	for _, id in RESEARCH_ORDER do
		if unlocked[id] then
			local node = RESEARCH_TREE[id]
			stats.maxHeat += node.MaxHeatBonus or 0
			stats.heatDecay += node.DecayRateBonus or 0
			stats.maxForgeTier = math.max(stats.maxForgeTier, node.UnlocksMaxOreTier or 0)
			stats.rebirth = stats.rebirth or node.UnlocksRebirth == true
		end
	end
	stats.maxForgeTier = math.min(stats.maxForgeTier, Config.MAX_ORE_TIER)
	return stats
end

-- Short effect line for the tree UI, built from the tunable numbers.
function Config.researchEffectText(id: ResearchNodeId): string
	local node = Config.getResearchNode(id)
	if node.MaxHeatBonus then
		return `Max Heat {Config.HEAT_MAX} -> {Config.HEAT_MAX + node.MaxHeatBonus}`
	elseif node.DecayRateBonus then
		return `Heat decay +{node.DecayRateBonus}/s`
	elseif node.UnlocksMaxOreTier then
		return `Forge merges up to {Config.getOreTier(node.UnlocksMaxOreTier).name}`
	elseif node.UnlocksRebirth then
		return "Rebirth unlocked"
	end
	return ""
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
