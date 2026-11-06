--!strict
--[[
	PetConfig (ReplicatedStorage)
	Pure rules for eggs and pets: rarities + weights (shown on every egg: odds disclosure),
	per-zone egg cost, pet spawn bonus, equip slots, best-pet selection.
	Standards: System/Luau-Architecture §1.4 (shared = pure rules). Rolls take an injected Random.
	Spec: Projects/Clone-Army/tests/PetConfig.spec.luau
]]

local PetConfig = {}

PetConfig.MAX_OWNED = 100
PetConfig.MAX_ID_LENGTH = 40 -- GenerateGUID(false) is 36
PetConfig.BASE_SLOTS = 3
PetConfig.MAX_SLOTS = 8
PetConfig.REBIRTHS_PER_SLOT = 5
PetConfig.EGG_BASE_COST = 100 -- zone 1 egg, in coins
PetConfig.EGG_COST_GROWTH = 8 -- per zone (matches wall HP growth)
PetConfig.BONUS_ZONE_GROWTH = 3 -- pet bonus x per zone
PetConfig.VAULT_SLOTS = 3 -- unhatched eggs incubating (stealable in raids)
PetConfig.HATCH_SECONDS_PER_ZONE = 60
-- Hard caps for stored data, including gamepass extras (ShopConfig PetSlot +1, BigVault +3).
PetConfig.ABS_MAX_SLOTS = 9
PetConfig.ABS_MAX_VAULT = 6

-- Incubation time of a vault egg from zone `zone` (60 s in zone 1 ... 8 min in zone 8).
function PetConfig.hatchSeconds(zone: number): number
	return PetConfig.HATCH_SECONDS_PER_ZONE * math.max(1, math.floor(zone))
end

-- One of ORDER below. A plain string alias: the type solver widens singleton unions through
-- loops and tables, so validity is enforced at runtime by isRarity (sanitize + client checks).
export type Rarity = string

export type RarityInfo = {
	weight: number, -- percent; all weights sum to 100
	bonus: number, -- additive spawn bonus in zone 1 (0.05 = +5%)
	color: Color3,
	animal: string, -- display name suffix
}

local ORDER = { "Common", "Uncommon", "Rare", "Epic", "Legendary" } :: { Rarity }

local RARITIES: { [string]: RarityInfo } = {
	Common = { weight = 60, bonus = 0.05, color = Color3.fromRGB(200, 200, 200), animal = "Pup" },
	Uncommon = { weight = 25, bonus = 0.15, color = Color3.fromRGB(110, 220, 110), animal = "Kitty" },
	Rare = { weight = 10, bonus = 0.4, color = Color3.fromRGB(80, 160, 255), animal = "Fox" },
	Epic = { weight = 4.5, bonus = 1.2, color = Color3.fromRGB(190, 90, 255), animal = "Owl" },
	Legendary = { weight = 0.5, bonus = 4, color = Color3.fromRGB(255, 200, 40), animal = "Dragon" },
	-- Shop-only (ShopConfig ExclusivePet): weight 0 and not in ORDER, so eggs can never roll it.
	Exclusive = { weight = 0, bonus = 6, color = Color3.fromRGB(255, 90, 170), animal = "Clone Cat" },
}

PetConfig.TOTAL_WEIGHT = 100

-- Lucky Eggs gamepass: Rare, Epic and Legendary weights x LUCK_MULT; Common absorbs the
-- difference so the total stays 100. Both tables are shown on every egg sign (odds disclosure).
PetConfig.LUCK_MULT = 3
local LUCKY_BOOSTED: { [string]: boolean } = { Rare = true, Epic = true, Legendary = true }

local function weightOf(rarity: string, lucky: boolean): number
	local base = RARITIES[rarity].weight
	if not lucky then
		return base
	end
	if LUCKY_BOOSTED[rarity] then
		return base * PetConfig.LUCK_MULT
	end
	if rarity == "Common" then
		local extra = 0
		for r in LUCKY_BOOSTED do
			extra += RARITIES[r].weight * (PetConfig.LUCK_MULT - 1)
		end
		return base - extra
	end
	return base
end

function PetConfig.weight(rarity: string, lucky: boolean?): number
	return if RARITIES[rarity] then weightOf(rarity, lucky == true) else 0
end

function PetConfig.order(): { Rarity }
	return table.clone(ORDER)
end

function PetConfig.isRarity(value: unknown): boolean
	return typeof(value) == "string" and RARITIES[value] ~= nil
end

function PetConfig.get(rarity: string): RarityInfo
	return RARITIES[rarity]
end

-- u in [0, 1] -> rarity, walking the weights in ORDER (boundaries tested in the spec).
function PetConfig.rollFromUnit(u: number, lucky: boolean?): Rarity
	local x = math.clamp(u, 0, 1) * PetConfig.TOTAL_WEIGHT
	local acc = 0
	for _, r in ORDER do
		acc += weightOf(r, lucky == true)
		if x < acc then
			return r
		end
	end
	return ORDER[#ORDER]
end

function PetConfig.roll(rng: Random, lucky: boolean?): Rarity
	return PetConfig.rollFromUnit(rng:NextNumber(), lucky)
end

function PetConfig.eggCost(zone: number): number
	return math.floor(PetConfig.EGG_BASE_COST * PetConfig.EGG_COST_GROWTH ^ (zone - 1))
end

function PetConfig.petBonus(zone: number, rarity: string): number
	local info = RARITIES[rarity]
	if not info then
		return 0
	end
	return info.bonus * PetConfig.BONUS_ZONE_GROWTH ^ (zone - 1)
end

function PetConfig.petName(zoneName: string, rarity: string): string
	return `{zoneName} {RARITIES[rarity].animal}`
end

function PetConfig.equipSlots(rebirths: number): number
	return math.min(PetConfig.MAX_SLOTS, PetConfig.BASE_SLOTS + math.floor(math.max(0, rebirths) / PetConfig.REBIRTHS_PER_SLOT))
end

export type PetRecord = { zone: number, rarity: Rarity }

-- Ids of the `slots` strongest pets, strongest first; ties broken by id so the result is stable.
function PetConfig.bestIds(pets: { [string]: PetRecord }, slots: number): { string }
	local ids: { string } = {}
	for id in pets do
		table.insert(ids, id)
	end
	table.sort(ids, function(a: string, b: string): boolean
		local ba, bb = PetConfig.petBonus(pets[a].zone, pets[a].rarity), PetConfig.petBonus(pets[b].zone, pets[b].rarity)
		if ba ~= bb then
			return ba > bb
		end
		return a < b
	end)
	local out: { string } = {}
	for i = 1, math.min(slots, #ids) do
		out[i] = ids[i]
	end
	return out
end

-- Sum of the equipped pets' bonuses (unknown ids are ignored).
function PetConfig.totalBonus(pets: { [string]: PetRecord }, equipped: { string }): number
	local sum = 0
	for _, id in equipped do
		local rec = pets[id]
		if rec then
			sum += PetConfig.petBonus(rec.zone, rec.rarity)
		end
	end
	return sum
end

-- "Common 60% · Uncommon 25% · ..." for egg signs (odds disclosure).
function PetConfig.oddsText(lucky: boolean?): string
	local parts = {}
	for _, r in ORDER do
		table.insert(parts, `{r} {weightOf(r, lucky == true)}%`)
	end
	return table.concat(parts, " · ")
end

-- "+40%" / "+1.2K%"-style label for a bonus.
function PetConfig.bonusText(bonus: number): string
	local pct = bonus * 100
	if pct >= 1000 then
		return string.format("+%.1fK%%", pct / 1000)
	end
	return string.format("+%d%%", math.floor(pct + 0.5))
end

return table.freeze(PetConfig)
