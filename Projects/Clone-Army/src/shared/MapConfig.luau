--!strict
--[[
	MapConfig (ReplicatedStorage)
	Pure rules for the world around the barricade lane: zone themes, scenery placement, hub and arch geometry.
	No Instances here; MapService turns these rows into parts. Deterministic (seeded), so server and spec agree.
	Reference: References/SmashBrain/06 Maps and Worlds/.../Map - Simulator Zone Worlds (linear chain, gate = landmark,
	unique art for the gate, repeating props elsewhere).
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/MapConfig.spec.luau
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))

local MapConfig = {}

MapConfig.GROUND_WIDTH = 360 -- studs, centred on the lane
MapConfig.GROUND_TOP = -0.2 -- just under the lane floor (lane floor top is 0.05)
MapConfig.GROUND_THICKNESS = 6
MapConfig.CLEARANCE = 40 -- scenery centre never closer than this to the lane centre line (rails sit at 21; props are <= 10 studs half-width at scale 1, <= 15 at max scale)
MapConfig.SPREAD = 130 -- scenery spans CLEARANCE .. CLEARANCE + SPREAD from the centre line
MapConfig.PROPS_PER_SIDE = 12 -- per zone, per side
MapConfig.ARCH_POST_X = 25 -- arch posts stand just outside the glass side rails
MapConfig.ARCH_HEIGHT = 48
MapConfig.HUB_LENGTH = 190 -- grass hub in front of the lane (+Z of the lane origin)

export type Theme = {
	material: string, -- Enum.Material name for the ground
	groundShade: number, -- 0..1 lerp of the zone colour toward black for the ground
	kinds: { string }, -- prop kinds MapService can build, a kind listed twice is twice as likely
}

-- Index matches LaneConfig.ZONES.
MapConfig.THEMES = table.freeze({
	table.freeze({ material = "Grass", groundShade = 0.35, kinds = table.freeze({ "Tree", "Fence", "Flowers", "Doghouse" }) }),
	table.freeze({ material = "Grass", groundShade = 0.55, kinds = table.freeze({ "House", "Tree", "Mailbox", "Fence" }) }),
	table.freeze({ material = "Asphalt", groundShade = 0.5, kinds = table.freeze({ "Skyscraper", "Lamp", "Skyscraper", "Billboard" }) }),
	table.freeze({ material = "Metal", groundShade = 0.55, kinds = table.freeze({ "Smokestack", "Crates", "Pipe", "Smokestack" }) }),
	table.freeze({ material = "Sand", groundShade = 0.2, kinds = table.freeze({ "Cactus", "Mesa", "Cactus", "Dune" }) }),
	table.freeze({ material = "Snow", groundShade = 0.05, kinds = table.freeze({ "IceSpike", "Snowman", "IceSpike", "Pine" }) }),
	table.freeze({ material = "Basalt", groundShade = 0.6, kinds = table.freeze({ "LavaRock", "LavaPool", "LavaRock", "Spire" }) }),
	table.freeze({ material = "Slate", groundShade = 0.7, kinds = table.freeze({ "Asteroid", "Crystal", "Asteroid", "Planet" }) }),
} :: { Theme })

assert(#MapConfig.THEMES == Lane.ZONE_COUNT, "MapConfig.THEMES must have one theme per LaneConfig zone")

export type Prop = {
	kind: string,
	side: number, -- -1 left, 1 right
	x: number, -- distance from the lane centre line (always >= CLEARANCE)
	t: number, -- 0..1 along the zone, from its entrance toward its boss gate
	scale: number,
	yaw: number, -- degrees
}

-- Length of one zone along the lane, including the gap before its first wall.
function MapConfig.zoneLength(): number
	return Lane.WALLS_PER_ZONE * Lane.SPACING + Lane.ZONE_GAP
end

-- World Z where a zone starts (its entrance), matching LaneService's floor slab.
function MapConfig.zoneStartZ(zone: number): number
	return Lane.ORIGIN.Z - (zone - 1) * MapConfig.zoneLength()
end

-- Deterministic scenery for one zone. Empty for an invalid zone.
function MapConfig.propsFor(zone: number): { Prop }
	local theme = MapConfig.THEMES[zone]
	if zone ~= math.floor(zone) or theme == nil then
		return {}
	end
	local rng = Random.new(zone * 7919)
	local props: { Prop } = {}
	local count = MapConfig.PROPS_PER_SIDE
	local kinds = theme.kinds
	for _, side in { -1, 1 } do
		for i = 1, count do
			-- One prop per equal slice of the zone, jittered inside it; first/last 4% kept clear for arches.
			local t = 0.04 + 0.92 * ((i - 1 + rng:NextNumber(0.15, 0.85)) / count)
			-- Bias toward the lane so players see scenery without it crowding the walls.
			local depth = rng:NextNumber() ^ 1.6
			table.insert(props, {
				kind = kinds[rng:NextInteger(1, #kinds)] :: string,
				side = side,
				x = MapConfig.CLEARANCE + depth * MapConfig.SPREAD,
				t = t,
				scale = rng:NextNumber(0.8, 1.5),
				yaw = rng:NextNumber(0, 360),
			})
		end
	end
	return props
end


export type Mood = { ambient: Color3, fog: Color3, fogEnd: number, clock: number }

-- Lighting mood per zone (index = zone). Hub uses zone 1.
MapConfig.MOODS = table.freeze({
	table.freeze({ ambient = Color3.fromRGB(150, 170, 140), fog = Color3.fromRGB(200, 230, 255), fogEnd = 1400, clock = 14 }),
	table.freeze({ ambient = Color3.fromRGB(170, 150, 130), fog = Color3.fromRGB(255, 225, 190), fogEnd = 1300, clock = 16.5 }),
	table.freeze({ ambient = Color3.fromRGB(120, 130, 155), fog = Color3.fromRGB(170, 180, 200), fogEnd = 1000, clock = 12 }),
	table.freeze({ ambient = Color3.fromRGB(150, 110, 80), fog = Color3.fromRGB(190, 140, 100), fogEnd = 800, clock = 17.5 }),
	table.freeze({ ambient = Color3.fromRGB(190, 160, 110), fog = Color3.fromRGB(250, 225, 170), fogEnd = 1500, clock = 13 }),
	table.freeze({ ambient = Color3.fromRGB(130, 160, 200), fog = Color3.fromRGB(215, 235, 255), fogEnd = 900, clock = 10 }),
	table.freeze({ ambient = Color3.fromRGB(160, 70, 50), fog = Color3.fromRGB(120, 40, 30), fogEnd = 700, clock = 19 }),
	table.freeze({ ambient = Color3.fromRGB(90, 70, 150), fog = Color3.fromRGB(30, 20, 70), fogEnd = 1200, clock = 0 }),
} :: { Mood })

assert(#MapConfig.MOODS == Lane.ZONE_COUNT, "MapConfig.MOODS must have one mood per LaneConfig zone")

-- Zone whose stretch of the world contains this Z (hub and anything in front of the lane = 1, past the end = last).
function MapConfig.zoneAtZ(z: number): number
	if z ~= z then
		return 1
	end
	local zone = math.floor((Lane.ORIGIN.Z - z) / MapConfig.zoneLength()) + 1
	return math.clamp(zone, 1, Lane.ZONE_COUNT)
end

return MapConfig
