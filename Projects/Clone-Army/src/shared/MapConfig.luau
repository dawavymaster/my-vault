--!strict
--[[
	MapConfig (ReplicatedStorage)
	Pure rules for the world around the barricade lane: floating zone islands, palettes, scenery placement,
	gates, lanterns, lighting moods and collision group names.
	No Instances here; MapService turns these rows into parts. Deterministic (seeded), so server and spec agree.
	References:
	- References/Games/Plus1-Anime-Eyes (+1 Anime Eyes screenshots): stud-textured floating stage worlds in an
	  open sky, coloured path with a darker trim, stone lanterns along it, red torii gates, voxel hills/trees,
	  a big "STAGE n / RECOMMENDED x" banner on entry.
	- References/SmashBrain/06 Maps and Worlds/.../Map - Simulator Zone Worlds (linear chain, gate = landmark,
	  unique art for the gate, repeating props elsewhere).
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/MapConfig.spec.luau
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))

local MapConfig = {}

-- Collision groups (registered by MapService). Wall debris collides with the floor but never with characters.
MapConfig.DEBRIS_GROUP = "Debris"
MapConfig.CHARACTER_GROUP = "Characters"

-- Floating islands: everything outside an island is open sky.
MapConfig.ISLAND_WIDTH = 150 -- studs, centred on the lane
MapConfig.ISLAND_TOP = -0.2 -- just under the lane floor (lane floor top is 0.05)
MapConfig.TOP_THICKNESS = 4 -- coloured top layer (studded)
MapConfig.SIDE_THICKNESS = 16 -- "dirt" layer under it, visible from the lane edge
MapConfig.ROOT_THICKNESS = 18 -- narrower rocky root under the dirt so islands read as floating chunks
MapConfig.ROOT_INSET = 24 -- the root is this much narrower on each side

-- Scenery strip on each side of the lane.
MapConfig.CLEARANCE = 36 -- scenery centre never closer than this to the lane centre line (rails 21, lanterns 25)
MapConfig.SPREAD = 24 -- scenery spans CLEARANCE .. CLEARANCE + SPREAD (props <= 12 half-width at scale 1)
MapConfig.SCALE_MIN = 0.8
MapConfig.SCALE_MAX = 1.2
MapConfig.PROPS_PER_SIDE = 12 -- per zone, per side

MapConfig.LANTERN_X = 25 -- stone lanterns just outside the lane rails
MapConfig.GATE_POST_X = 27 -- torii posts
MapConfig.GATE_HEIGHT = 46
MapConfig.HUB_LENGTH = 150 -- hub island in front of the lane (+Z of the lane origin)
MapConfig.HUB_WALL_HEIGHT = 30 -- invisible fence round the hub island edge

export type Theme = {
	top: Color3, -- island top colour
	side: Color3, -- island dirt layer
	root: Color3, -- island underside
	path: Color3, -- lane floor
	trim: Color3, -- lane edge trim
	kinds: { string }, -- prop kinds MapService can build; a kind listed twice is twice as likely
}

local function rgb(r: number, g: number, b: number): Color3
	return Color3.fromRGB(r, g, b)
end

-- Index matches LaneConfig.ZONES. Saturated, toy-like palettes (reference: Shinobi Lands green + purple path).
MapConfig.THEMES = table.freeze({
	table.freeze({ -- Backyard
		top = rgb(120, 220, 60), side = rgb(190, 110, 50), root = rgb(110, 85, 70),
		path = rgb(175, 150, 245), trim = rgb(95, 60, 200),
		kinds = table.freeze({ "Tree", "Hill", "Tree", "Fence", "Doghouse", "Flowers" }),
	}),
	table.freeze({ -- Suburb
		top = rgb(100, 200, 90), side = rgb(200, 140, 70), root = rgb(120, 95, 75),
		path = rgb(255, 170, 200), trim = rgb(220, 60, 120),
		kinds = table.freeze({ "House", "Tree", "House", "Mailbox", "Fence" }),
	}),
	table.freeze({ -- City
		top = rgb(110, 120, 140), side = rgb(80, 85, 100), root = rgb(60, 62, 72),
		path = rgb(90, 200, 255), trim = rgb(30, 110, 220),
		kinds = table.freeze({ "Skyscraper", "Skyscraper", "Lamp", "Billboard" }),
	}),
	table.freeze({ -- Factory
		top = rgb(150, 150, 155), side = rgb(200, 110, 50), root = rgb(90, 70, 60),
		path = rgb(255, 200, 60), trim = rgb(40, 40, 45),
		kinds = table.freeze({ "Smokestack", "Crates", "Pipe", "Smokestack" }),
	}),
	table.freeze({ -- Desert
		top = rgb(250, 215, 120), side = rgb(225, 150, 80), root = rgb(170, 110, 70),
		path = rgb(255, 140, 80), trim = rgb(190, 70, 40),
		kinds = table.freeze({ "Pyramid", "Cactus", "Cactus", "Mesa" }),
	}),
	table.freeze({ -- Ice
		top = rgb(240, 250, 255), side = rgb(140, 200, 255), root = rgb(90, 140, 210),
		path = rgb(120, 220, 255), trim = rgb(40, 120, 230),
		kinds = table.freeze({ "IceSpike", "Pine", "IceSpike", "Snowman" }),
	}),
	table.freeze({ -- Volcano
		top = rgb(100, 65, 65), side = rgb(170, 50, 35), root = rgb(55, 35, 35),
		path = rgb(255, 90, 50), trim = rgb(150, 20, 20),
		kinds = table.freeze({ "LavaRock", "LavaPool", "Spire", "LavaRock" }),
	}),
	table.freeze({ -- Space
		top = rgb(70, 50, 140), side = rgb(130, 70, 220), root = rgb(40, 30, 80),
		path = rgb(200, 120, 255), trim = rgb(255, 80, 220),
		kinds = table.freeze({ "Crystal", "Asteroid", "Planet", "Crystal" }),
	}),
} :: { Theme })

assert(#MapConfig.THEMES == Lane.ZONE_COUNT, "MapConfig.THEMES must have one theme per LaneConfig zone")

export type Prop = {
	kind: string,
	side: number, -- -1 left, 1 right
	x: number, -- distance from the lane centre line (CLEARANCE .. CLEARANCE + SPREAD)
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
			-- One prop per equal slice of the zone, jittered inside it; first/last 5% kept clear for gates.
			local t = 0.05 + 0.9 * ((i - 1 + rng:NextNumber(0.15, 0.85)) / count)
			table.insert(props, {
				kind = kinds[rng:NextInteger(1, #kinds)] :: string,
				side = side,
				x = MapConfig.CLEARANCE + rng:NextNumber() * MapConfig.SPREAD,
				t = t,
				scale = rng:NextNumber(MapConfig.SCALE_MIN, MapConfig.SCALE_MAX),
				-- Voxel props snap to 90 degree turns so they line up with the studded grid.
				yaw = rng:NextInteger(0, 3) * 90,
			})
		end
	end
	return props
end

-- World Z of every stone lantern pair in a zone: midway between walls, so they never sit in a wall.
function MapConfig.lanternZs(zone: number): { number }
	if zone ~= math.floor(zone) or zone < 1 or zone > Lane.ZONE_COUNT then
		return {}
	end
	local zs = {}
	for wall = 1, Lane.WALLS_PER_ZONE do
		table.insert(zs, Lane.wallZ(zone, wall) + Lane.SPACING / 2)
	end
	return zs
end

export type Mood = { ambient: Color3, fog: Color3, fogEnd: number, clock: number }

-- Lighting mood per zone (index = zone). Hub uses zone 1.
MapConfig.MOODS = table.freeze({
	table.freeze({ ambient = rgb(150, 170, 140), fog = rgb(200, 230, 255), fogEnd = 1400, clock = 14 }),
	table.freeze({ ambient = rgb(170, 150, 130), fog = rgb(255, 225, 190), fogEnd = 1300, clock = 16.5 }),
	table.freeze({ ambient = rgb(120, 130, 155), fog = rgb(170, 180, 200), fogEnd = 1000, clock = 12 }),
	table.freeze({ ambient = rgb(150, 110, 80), fog = rgb(190, 140, 100), fogEnd = 800, clock = 17.5 }),
	table.freeze({ ambient = rgb(190, 160, 110), fog = rgb(250, 225, 170), fogEnd = 1500, clock = 13 }),
	table.freeze({ ambient = rgb(130, 160, 200), fog = rgb(215, 235, 255), fogEnd = 900, clock = 10 }),
	table.freeze({ ambient = rgb(190, 100, 80), fog = rgb(150, 60, 40), fogEnd = 900, clock = 17.8 }),
	table.freeze({ ambient = rgb(140, 110, 210), fog = rgb(60, 40, 110), fogEnd = 1400, clock = 20.5 }),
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

-- Entry banner for a zone ("STAGE 1 / RECOMMENDED CHAKRA 10" in the reference): title and the
-- recommended Army Power (first wall's HP; the caller formats it). ("", 0) for an invalid zone.
function MapConfig.bannerFor(zone: number): (string, number)
	local info = Lane.ZONES[zone]
	if info == nil then
		return "", 0
	end
	return `ZONE {zone}: {string.upper(info.name)}`, Lane.wallHp(zone, 1)
end

return MapConfig
