--!strict
--[[
	RaidConfig (ReplicatedStorage)
	Pure raid rules: send %, attack/defense power, win chance, power brackets, loot, casualties,
	shields and cooldowns. The server rolls with its own Random; the client uses the same functions
	only to preview odds (the server recomputes everything).
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/RaidConfig.spec.luau
]]

local RaidConfig = {}

RaidConfig.MIN_PERCENT = 0.1
RaidConfig.MAX_PERCENT = 0.9
RaidConfig.PERCENT_STEP = 0.05
RaidConfig.DEFENDER_BONUS = 0.2 -- defense = clones x 1.2
RaidConfig.MIN_RATIO = 0.25 -- target power / attacker power allowed range
RaidConfig.MAX_RATIO = 4
RaidConfig.UP_LOOT_MULT = 1.5 -- raiding a stronger player
RaidConfig.COIN_STEAL = 0.1 -- share of the target's coins
RaidConfig.WIN_CASUALTIES = 0.25 -- share of sent clones lost even on a win (all are lost on a loss)
RaidConfig.MIN_CHANCE = 0.05
RaidConfig.MAX_CHANCE = 0.95
RaidConfig.NEW_PLAYER_SHIELD = 600 -- seconds
RaidConfig.RAIDED_SHIELD = 180
RaidConfig.RAIDER_COOLDOWN = 60
RaidConfig.PAIR_COOLDOWN = 300

export type Loot = string -- "coins" | "egg"; validated at runtime by isLoot (singleton unions widen)
export type Bracket = "ok" | "weak" | "strong"

local function finite(n: number): boolean
	return n == n and n ~= math.huge and n ~= -math.huge
end

-- Snaps a requested send share to the allowed range and step; nil for NaN / inf / non-numbers.
function RaidConfig.clampPercent(p: unknown): number?
	if typeof(p) ~= "number" or not finite(p) then
		return nil
	end
	local snapped = math.floor(p / RaidConfig.PERCENT_STEP + 0.5) * RaidConfig.PERCENT_STEP
	return math.clamp(snapped, RaidConfig.MIN_PERCENT, RaidConfig.MAX_PERCENT)
end

function RaidConfig.isLoot(value: unknown): boolean
	return value == "coins" or value == "egg"
end

function RaidConfig.attackPower(clones: number, percent: number): number
	return math.floor(math.max(0, clones) * percent)
end

function RaidConfig.defensePower(clones: number): number
	return math.floor(math.max(0, clones) * (1 + RaidConfig.DEFENDER_BONUS))
end

-- Contest odds: atk / (atk + def), clamped to [MIN_CHANCE, MAX_CHANCE]. 0 with no attack.
function RaidConfig.winChance(attack: number, defense: number): number
	if attack <= 0 then
		return 0
	end
	if defense <= 0 then
		return RaidConfig.MAX_CHANCE
	end
	return math.clamp(attack / (attack + defense), RaidConfig.MIN_CHANCE, RaidConfig.MAX_CHANCE)
end

-- Is the target inside the allowed power range of the attacker (by clone totals)?
function RaidConfig.bracket(attackerClones: number, targetClones: number): Bracket
	if attackerClones <= 0 then
		return "strong"
	end
	if targetClones < attackerClones * RaidConfig.MIN_RATIO then
		return "weak"
	end
	if targetClones > attackerClones * RaidConfig.MAX_RATIO then
		return "strong"
	end
	return "ok"
end

function RaidConfig.isRaidingUp(attackerClones: number, targetClones: number): boolean
	return targetClones > attackerClones
end

function RaidConfig.coinLoot(targetCoins: number, raidingUp: boolean): number
	local mult = if raidingUp then RaidConfig.UP_LOOT_MULT else 1
	return math.floor(math.max(0, targetCoins) * RaidConfig.COIN_STEAL * mult)
end

function RaidConfig.casualties(sent: number, won: boolean): number
	return if won then math.floor(sent * RaidConfig.WIN_CASUALTIES) else sent
end

-- u in [0, 1): the attacker wins when u < chance.
function RaidConfig.resolve(attack: number, defense: number, u: number): boolean
	return u < RaidConfig.winChance(attack, defense)
end

-- "4:05" for a countdown in seconds (0 -> "0:00").
function RaidConfig.clock(seconds: number): string
	local s = math.max(0, math.ceil(seconds))
	return string.format("%d:%02d", s // 60, s % 60)
end

return table.freeze(RaidConfig)
