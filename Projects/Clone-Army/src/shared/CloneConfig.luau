--!strict
--[[
	CloneConfig (ReplicatedStorage)
	Pure rules for +1 Clone Every Second: spawn rate, tap value, offline gain, merge tiers,
	render plan, number formatting. No state, no yields; safe on server and client.
	Standards: System/Luau-Architecture §1.4 (shared = pure rules), Engineering-Rules §21 (render cap).
	Spec: Projects/Clone-Army/tests/CloneConfig.spec.luau
]]

local CloneConfig = {}

CloneConfig.DATA_VERSION = 7 -- v2: lane; v3: pets; v4: vault, shieldUntil; v5: receipts; v6: daily, codes; v7: onboardSteps
CloneConfig.STORE_NAME = "CloneArmyData_v1"

CloneConfig.BASE_SPAWN_PER_SEC = 1 -- the "+1"
CloneConfig.TAP_MAX_PER_SEC = 4 -- server token bucket (capacity and refill per second)
CloneConfig.TAP_CLIENT_REFILL = 3.8 -- client predicts a hair slower, so jitter never shows a pop the server rejects
CloneConfig.TAP_RATE_SHARE = 0.25 -- a tap grants 25% of a second's spawn (min 1)
CloneConfig.OFFLINE_RATE = 0.25 -- offline gain = 25% of spawn rate
CloneConfig.OFFLINE_CAP_SECONDS = 8 * 3600
CloneConfig.REBIRTH_BONUS = 0.5 -- +50% spawn per rebirth, ADDITIVE (compounding ran away in the balance sim)
CloneConfig.MERGE_SIZE = 10 -- 10 of tier n -> 1 of tier n+1
CloneConfig.MAX_RENDERED = 30 -- follower models drawn for your own army (client)
CloneConfig.OTHER_RENDERED = 6 -- follower models drawn for each other player's army
CloneConfig.MAX_CLONES = 1e15 -- hard clamp; past this the doc's prestige layer takes over

export type Tier = { name: string, scale: number }

-- Index 1 = tier 0 (a single clone). Worth MERGE_SIZE^(index-1) clones each.
CloneConfig.TIERS = table.freeze({
	table.freeze({ name = "Clone", scale = 1 }),
	table.freeze({ name = "Twin", scale = 1.4 }),
	table.freeze({ name = "Squad", scale = 2 }),
	table.freeze({ name = "Titan", scale = 3 }),
	table.freeze({ name = "Colossus", scale = 4.5 }),
	table.freeze({ name = "Mega", scale = 6 }),
	table.freeze({ name = "Omega", scale = 8 }),
} :: { Tier })

local TIER_COUNT = #CloneConfig.TIERS

export type Skin = { minRebirths: number, name: string, color: Color3 }

-- Clone army tint unlocked by rebirths (highest qualifying wins). Cosmetic only.
CloneConfig.SKINS = table.freeze({
	table.freeze({ minRebirths = 5, name = "Shadow", color = Color3.fromRGB(40, 40, 60) }),
	table.freeze({ minRebirths = 10, name = "Gold", color = Color3.fromRGB(255, 200, 40) }),
	table.freeze({ minRebirths = 25, name = "Glitch", color = Color3.fromRGB(180, 60, 255) }),
} :: { Skin })

function CloneConfig.skinFor(rebirths: number): Skin?
	local best: Skin? = nil
	for _, skin in CloneConfig.SKINS do
		if rebirths >= skin.minRebirths then
			best = skin
		end
	end
	return best
end

-- Spawn multiplier from rebirths alone (+50% each, additive: 1, 1.5, 2, 2.5, ...).
function CloneConfig.rebirthMultiplier(rebirths: number): number
	local r = if rebirths ~= rebirths or rebirths < 0 then 0 else math.floor(rebirths)
	return 1 + CloneConfig.REBIRTH_BONUS * r
end

local function finiteNonNeg(n: number): number
	if n ~= n or n == math.huge or n < 0 then
		return 0
	end
	return n
end

-- Clones per second. petBonus is additive (0.25 = +25%).
function CloneConfig.spawnRate(petBonus: number, rebirths: number): number
	local rb = math.max(0, math.floor(finiteNonNeg(rebirths)))
	return CloneConfig.BASE_SPAWN_PER_SEC * (1 + finiteNonNeg(petBonus)) * (1 + CloneConfig.REBIRTH_BONUS * rb)
end

-- Clones granted by one accepted tap.
function CloneConfig.tapValue(rate: number): number
	return math.max(1, math.floor(finiteNonNeg(rate) * CloneConfig.TAP_RATE_SHARE))
end

-- Clones earned while away. secondsAway is clamped to [0, OFFLINE_CAP_SECONDS].
function CloneConfig.offlineGain(rate: number, secondsAway: number): number
	local secs = math.clamp(finiteNonNeg(secondsAway), 0, CloneConfig.OFFLINE_CAP_SECONDS)
	return math.floor(finiteNonNeg(rate) * CloneConfig.OFFLINE_RATE * secs)
end

function CloneConfig.clampClones(n: number): number
	return math.clamp(finiteNonNeg(n), 0, CloneConfig.MAX_CLONES)
end

-- Splits a clone total into merged units per tier: { [tierIndex]: count }.
-- Lower tiers hold the base-10 digits; the top tier absorbs everything above it.
function CloneConfig.decompose(total: number): { number }
	local whole = math.floor(CloneConfig.clampClones(total))
	local counts = table.create(TIER_COUNT, 0)
	for i = 1, TIER_COUNT - 1 do
		local unit = CloneConfig.MERGE_SIZE ^ (i - 1)
		counts[i] = math.floor(whole / unit) % CloneConfig.MERGE_SIZE
	end
	counts[TIER_COUNT] = math.floor(whole / CloneConfig.MERGE_SIZE ^ (TIER_COUNT - 1))
	return counts
end

-- Highest tier index with at least one unit (0 when total < 1).
function CloneConfig.topTier(total: number): number
	local counts = CloneConfig.decompose(total)
	for i = TIER_COUNT, 1, -1 do
		if counts[i] > 0 then
			return i
		end
	end
	return 0
end

-- Tier index per follower to draw, biggest first, at most maxUnits.
function CloneConfig.renderPlan(total: number, maxUnits: number): { number }
	local counts = CloneConfig.decompose(total)
	local plan: { number } = {}
	local cap = math.max(0, math.floor(maxUnits))
	for i = TIER_COUNT, 1, -1 do
		for _ = 1, counts[i] do
			if #plan >= cap then
				return plan
			end
			table.insert(plan, i)
		end
	end
	return plan
end

-- Token bucket shared by server (authoritative) and client (prediction). Refills `refill` per
-- second up to TAP_MAX_PER_SEC, then spends one. Returns (accepted, tokensAfter).
function CloneConfig.spendTap(tokens: number, elapsed: number, refill: number?): (boolean, number)
	local perSec = refill or CloneConfig.TAP_MAX_PER_SEC
	local t = math.min(CloneConfig.TAP_MAX_PER_SEC, finiteNonNeg(tokens) + finiteNonNeg(elapsed) * perSec)
	if t < 1 then
		return false, t
	end
	return true, t - 1
end

local SUFFIXES = { "", "K", "M", "B", "T" }
CloneConfig.MANTISSA_FROM = 1e15 -- at and past this, "1.23e15" instead of a suffix

-- Two floored decimals with trailing zeros dropped: 1.5 -> "1.5", 2 -> "2", 9.999 -> "9.99".
local function twoDecimals(m: number): string
	local text = string.format("%.2f", math.floor(m * 100 + 1e-9) / 100) -- 2.3 * 100 = 229.999…
	return (string.gsub(string.gsub(text, "0+$", ""), "%.$", ""))
end

-- 999 -> "999", 1234 -> "1.2K", 15_300_000 -> "15.3M", 1.5e16 -> "1.5e16". Floors so it never overstates.
function CloneConfig.format(n: number): string
	local v = math.floor(finiteNonNeg(n))
	if v < 1000 then
		return tostring(v)
	end
	if v >= CloneConfig.MANTISSA_FROM then
		-- Fix log10 rounding against real powers so 1 <= v / 10^exp < 10 (division is monotonic).
		local exp = math.floor(math.log10(v))
		if 10 ^ exp > v then
			exp -= 1
		elseif 10 ^ (exp + 1) <= v then
			exp += 1
		end
		return `{twoDecimals(v / 10 ^ exp)}e{exp}`
	end
	local idx = 1
	while v >= 1000 and idx < #SUFFIXES do
		v /= 1000
		idx += 1
	end
	local tenths = math.floor(v * 10) / 10
	local text = if tenths == math.floor(tenths) then string.format("%d", tenths) else string.format("%.1f", tenths)
	return text .. SUFFIXES[idx]
end

-- Spawn rate label: one decimal below 100 (1.45 -> "1.4"; 2.0 -> "2"), else format().
function CloneConfig.formatRate(n: number): string
	local v = finiteNonNeg(n)
	if v >= 100 then
		return CloneConfig.format(v)
	end
	local tenths = math.floor(v * 10) / 10
	return if tenths == math.floor(tenths) then string.format("%d", tenths) else string.format("%.1f", tenths)
end

return table.freeze(CloneConfig)
