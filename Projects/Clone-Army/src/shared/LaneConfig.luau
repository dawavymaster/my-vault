--!strict
--[[
	LaneConfig (ReplicatedStorage)
	Pure rules for the barricade lane: zones, wall HP, coin rewards, egg walls, lane geometry.
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/LaneConfig.spec.luau
]]

local LaneConfig = {}

LaneConfig.WALLS_PER_ZONE = 10 -- the last one is the boss gate
LaneConfig.BASE_HP = 10
LaneConfig.WALL_GROWTH = 1.83 -- HP x per wall (balance pass 2026-11-05: first rebirth ~15-22 min)
LaneConfig.ZONE_GROWTH = 6 -- HP x per zone (lane complete ~27 h active)
LaneConfig.BOSS_MULT = 2 -- boss gate HP on top of its wall-curve HP
LaneConfig.COIN_SHARE = 0.25 -- coins = ceil(HP * share)
LaneConfig.EGG_EVERY = 5 -- walls 5, 10 drop an egg (bit 3)

-- Geometry (studs). The lane runs from ORIGIN toward -Z.
LaneConfig.ORIGIN = Vector3.new(0, 0, -30)
LaneConfig.WIDTH = 40
LaneConfig.SPACING = 40 -- between walls
LaneConfig.ZONE_GAP = 30 -- extra floor between a boss gate and the next zone's first wall
LaneConfig.WALL_HEIGHT = 20
LaneConfig.BOSS_HEIGHT = 32
LaneConfig.WALL_THICKNESS = 4
LaneConfig.REACH = 6 -- how close (studs from the wall's front face) a player must be to break it

export type Zone = { name: string, color: Color3 }

LaneConfig.ZONES = table.freeze({
	table.freeze({ name = "Backyard", color = Color3.fromRGB(120, 200, 90) }),
	table.freeze({ name = "Suburb", color = Color3.fromRGB(240, 190, 110) }),
	table.freeze({ name = "City", color = Color3.fromRGB(140, 150, 170) }),
	table.freeze({ name = "Factory", color = Color3.fromRGB(200, 120, 60) }),
	table.freeze({ name = "Desert", color = Color3.fromRGB(235, 210, 140) }),
	table.freeze({ name = "Ice", color = Color3.fromRGB(170, 220, 255) }),
	table.freeze({ name = "Volcano", color = Color3.fromRGB(220, 70, 40) }),
	table.freeze({ name = "Space", color = Color3.fromRGB(110, 80, 200) }),
} :: { Zone })

LaneConfig.ZONE_COUNT = #LaneConfig.ZONES

local function validIndex(zone: number, wall: number): boolean
	return zone == math.floor(zone)
		and wall == math.floor(wall)
		and zone >= 1
		and zone <= LaneConfig.ZONE_COUNT
		and wall >= 1
		and wall <= LaneConfig.WALLS_PER_ZONE
end

function LaneConfig.isBoss(wall: number): boolean
	return wall == LaneConfig.WALLS_PER_ZONE
end

function LaneConfig.isEggWall(wall: number): boolean
	return wall % LaneConfig.EGG_EVERY == 0
end

-- Army Power needed to break a wall. 0 for an invalid index.
function LaneConfig.wallHp(zone: number, wall: number): number
	if not validIndex(zone, wall) then
		return 0
	end
	local hp = LaneConfig.BASE_HP * LaneConfig.WALL_GROWTH ^ (wall - 1) * LaneConfig.ZONE_GROWTH ^ (zone - 1)
	if LaneConfig.isBoss(wall) then
		hp *= LaneConfig.BOSS_MULT
	end
	return math.floor(hp)
end

function LaneConfig.coinReward(zone: number, wall: number): number
	return math.ceil(LaneConfig.wallHp(zone, wall) * LaneConfig.COIN_SHARE)
end

-- Army Power from a clone total. Pet / gamepass multipliers join here in later bits.
function LaneConfig.power(clones: number): number
	if clones ~= clones or clones == math.huge or clones < 0 then
		return 0
	end
	return math.floor(clones)
end

-- Z of a wall's centre (walls sit across the lane, perpendicular to -Z).
function LaneConfig.wallZ(zone: number, wall: number): number
	local perZone = LaneConfig.WALLS_PER_ZONE * LaneConfig.SPACING + LaneConfig.ZONE_GAP
	return LaneConfig.ORIGIN.Z - ((zone - 1) * perZone + wall * LaneConfig.SPACING)
end

-- True if a position stands in front of (+Z side) the wall, within REACH, inside the lane width.
function LaneConfig.inReach(zone: number, wall: number, pos: Vector3): boolean
	local front = LaneConfig.wallZ(zone, wall) + LaneConfig.WALL_THICKNESS / 2
	local dz = pos.Z - front
	return dz >= -1 and dz <= LaneConfig.REACH and math.abs(pos.X - LaneConfig.ORIGIN.X) <= LaneConfig.WIDTH / 2 + 2
end

-- Progress after breaking (zone, wall). Past the final boss, zone = ZONE_COUNT + 1 (lane complete).
function LaneConfig.advance(zone: number, wallsBroken: number): (number, number)
	local broken = wallsBroken + 1
	if broken >= LaneConfig.WALLS_PER_ZONE then
		return math.min(zone + 1, LaneConfig.ZONE_COUNT + 1), 0
	end
	return zone, broken
end

-- Has the player broken this wall, given their progress?
function LaneConfig.isBroken(zone: number, wall: number, curZone: number, wallsBroken: number): boolean
	return zone < curZone or (zone == curZone and wall <= wallsBroken)
end

-- Rebirth gate: the boss you must have beaten. Every REBIRTHS_PER_ZONE rebirths it moves one
-- zone deeper (rebirths 0-2 need zone 1's boss, 3-5 zone 2's, ...), capped at the last zone.
LaneConfig.REBIRTHS_PER_ZONE = 3

function LaneConfig.rebirthZone(rebirths: number): number
	local r = if rebirths ~= rebirths or rebirths < 0 then 0 else math.floor(rebirths)
	return math.min(1 + math.floor(r / LaneConfig.REBIRTHS_PER_ZONE), LaneConfig.ZONE_COUNT)
end

-- Ascension: once the gate has reached the last zone, every further rebirth also needs a clone
-- total of (Space boss HP x 2^extra), doubling each time, so endgame rebirths can't chain.
LaneConfig.ASCENSION_GROWTH = 2

function LaneConfig.rebirthCloneCost(rebirths: number): number
	local r = if rebirths ~= rebirths or rebirths < 0 then 0 else math.floor(rebirths)
	local capRebirths = LaneConfig.REBIRTHS_PER_ZONE * (LaneConfig.ZONE_COUNT - 1)
	if r < capRebirths then
		return 0
	end
	return LaneConfig.wallHp(LaneConfig.ZONE_COUNT, LaneConfig.WALLS_PER_ZONE) * LaneConfig.ASCENSION_GROWTH ^ (r - capRebirths)
end

-- True when the player is past the required boss (their current zone is beyond it) and, in the
-- endgame, holds the ascension clone cost.
function LaneConfig.canRebirth(zone: number, rebirths: number, clones: number?): boolean
	return zone > LaneConfig.rebirthZone(rebirths) and (clones or 0) >= LaneConfig.rebirthCloneCost(rebirths)
end

return table.freeze(LaneConfig)
