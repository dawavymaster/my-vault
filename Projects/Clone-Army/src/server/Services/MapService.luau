--!strict
--[[
	MapService (ServerScriptService.Services)
	Dresses the world around the barricade lane: a themed ground slab and scenery per zone, a hub in front of
	the lane, and a landmark arch at every zone entrance (the boss-gate crossing) with the zone name on it.
	Static, anchored, non-colliding scenery only; no gameplay state, no remotes. Placement comes from
	MapConfig (pure, specced); this file only turns those rows into parts.
	Reference: References/SmashBrain/06 Maps and Worlds/.../Map - Simulator Zone Worlds (linear chain,
	unique art for gates, repeating cheap props elsewhere, one Model per zone so it can stream).
	Standards: System/Luau-Architecture, System/Memory-Management (map folder in the service maid).
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Map = require(ReplicatedStorage:WaitForChild("MapConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local log = Logger.new("MapService")

type Fields = {
	_maid: Maid.Maid,
}

local MapService = {}
MapService.__index = MapService

export type MapService = typeof(setmetatable({} :: Fields, MapService))

function MapService.new(): MapService
	local self: Fields = { _maid = Maid.new() }
	return setmetatable(self, MapService)
end

--------------------------------------------------------------------------------
-- Part helpers
--------------------------------------------------------------------------------

local function part(
	parent: Instance,
	name: string,
	size: Vector3,
	cf: CFrame,
	color: Color3,
	material: Enum.Material?,
	shape: Enum.PartType?
): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.Locked = true
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	if shape then
		p.Shape = shape
	end
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function rgb(r: number, g: number, b: number): Color3
	return Color3.fromRGB(r, g, b)
end

local function glow(p: Part)
	p.Material = Enum.Material.Neon
	local l = Instance.new("PointLight")
	l.Range = 24
	l.Brightness = 1.5
	l.Color = p.Color
	l.Parent = p
end

--------------------------------------------------------------------------------
-- Prop builders. `at` is the ground-level base CFrame (yaw applied); s = scale.
-- Each stays within ~10 studs half-width at s = 1 (MapConfig.CLEARANCE assumes this).
--------------------------------------------------------------------------------

type Builder = (m: Model, at: CFrame, s: number) -> ()

local Builders: { [string]: Builder } = {}

local function up(at: CFrame, x: number, y: number, z: number): CFrame
	return at * CFrame.new(x, y, z)
end

Builders.Tree = function(m, at, s)
	part(m, "Trunk", Vector3.new(10 * s, 3 * s, 3 * s), up(at, 0, 5 * s, 0), rgb(110, 75, 45), Enum.Material.Wood, Enum.PartType.Cylinder).CFrame = up(at, 0, 5 * s, 0) * CFrame.Angles(0, 0, math.rad(90))
	part(m, "Leaves", Vector3.new(14 * s, 14 * s, 14 * s), up(at, 0, 14 * s, 0), rgb(70, 160, 70), Enum.Material.Grass, Enum.PartType.Ball)
end
Builders.Fence = function(m, at, s)
	for i = -2, 2 do
		part(m, "Picket", Vector3.new(1 * s, 6 * s, 1 * s), up(at, i * 2.5 * s, 3 * s, 0), rgb(245, 240, 230), Enum.Material.Wood)
	end
	part(m, "Rail", Vector3.new(12 * s, 1 * s, 0.6 * s), up(at, 0, 4 * s, 0), rgb(235, 230, 220), Enum.Material.Wood)
end
Builders.Flowers = function(m, at, s)
	local colors = { rgb(255, 120, 150), rgb(255, 215, 90), rgb(190, 130, 255) }
	for i = 1, 6 do
		local a = i * 1.05
		part(m, "Stem", Vector3.new(0.4 * s, 2 * s, 0.4 * s), up(at, math.cos(a) * 4 * s, 1 * s, math.sin(a) * 4 * s), rgb(60, 140, 60), nil)
		part(m, "Bloom", Vector3.new(1.8 * s, 1.8 * s, 1.8 * s), up(at, math.cos(a) * 4 * s, 2.3 * s, math.sin(a) * 4 * s), colors[(i % 3) + 1] :: Color3, nil, Enum.PartType.Ball)
	end
end
Builders.Doghouse = function(m, at, s)
	part(m, "Body", Vector3.new(8 * s, 6 * s, 8 * s), up(at, 0, 3 * s, 0), rgb(200, 90, 60), Enum.Material.Wood)
	local roof = part(m, "Roof", Vector3.new(9 * s, 2 * s, 9 * s), up(at, 0, 7 * s, 0), rgb(120, 60, 40), Enum.Material.Wood)
	roof.Size = Vector3.new(9 * s, 1.5 * s, 9 * s)
	part(m, "Door", Vector3.new(3 * s, 3.5 * s, 0.4 * s), up(at, 0, 1.75 * s, 4.05 * s), rgb(40, 25, 20), nil)
end
Builders.House = function(m, at, s)
	part(m, "Walls", Vector3.new(14 * s, 9 * s, 12 * s), up(at, 0, 4.5 * s, 0), rgb(245, 225, 190), Enum.Material.Concrete)
	local roof = Instance.new("WedgePart")
	roof.Name = "Roof"
	roof.Anchored, roof.CanCollide, roof.CanQuery, roof.CanTouch, roof.Locked = true, false, false, false, true
	roof.Size = Vector3.new(14 * s, 5 * s, 6 * s)
	roof.Color = rgb(170, 70, 60)
	roof.Material = Enum.Material.Slate
	roof.CFrame = up(at, 0, 11.5 * s, 3 * s) * CFrame.Angles(0, math.rad(180), 0)
	roof.Parent = m
	local roofB = roof:Clone()
	roofB.CFrame = up(at, 0, 11.5 * s, -3 * s)
	roofB.Parent = m
	part(m, "Door", Vector3.new(2.5 * s, 5 * s, 0.4 * s), up(at, 0, 2.5 * s, 6.05 * s), rgb(90, 55, 35), Enum.Material.Wood)
	part(m, "Window", Vector3.new(3 * s, 3 * s, 0.4 * s), up(at, 4.5 * s, 5.5 * s, 6.05 * s), rgb(150, 210, 255), Enum.Material.Glass)
end
Builders.Mailbox = function(m, at, s)
	part(m, "Post", Vector3.new(0.8 * s, 4 * s, 0.8 * s), up(at, 0, 2 * s, 0), rgb(110, 75, 45), Enum.Material.Wood)
	part(m, "Box", Vector3.new(2 * s, 1.6 * s, 3 * s), up(at, 0, 4.6 * s, 0), rgb(60, 110, 200), nil)
end
Builders.Skyscraper = function(m, at, s)
	local h = (36 + (s * 17) % 30) * s
	local shade = 90 + math.floor((s * 100) % 50)
	part(m, "Tower", Vector3.new(16 * s, h, 16 * s), up(at, 0, h / 2, 0), rgb(shade, shade + 8, shade + 22), Enum.Material.Concrete)
	part(m, "Windows", Vector3.new(16.4 * s, h * 0.8, 10 * s), up(at, 0, h * 0.45, 0), rgb(120, 190, 255), Enum.Material.Glass)
	part(m, "Windows2", Vector3.new(10 * s, h * 0.8, 16.4 * s), up(at, 0, h * 0.45, 0), rgb(120, 190, 255), Enum.Material.Glass)
	part(m, "Roof", Vector3.new(10 * s, 2 * s, 10 * s), up(at, 0, h + s, 0), rgb(60, 65, 80), nil)
end
Builders.Lamp = function(m, at, s)
	part(m, "Pole", Vector3.new(0.8 * s, 16 * s, 0.8 * s), up(at, 0, 8 * s, 0), rgb(50, 55, 65), Enum.Material.Metal)
	local bulb = part(m, "Bulb", Vector3.new(2.4 * s, 2.4 * s, 2.4 * s), up(at, 0, 17 * s, 0), rgb(255, 235, 170), nil, Enum.PartType.Ball)
	glow(bulb)
end
Builders.Billboard = function(m, at, s)
	part(m, "Leg", Vector3.new(1.5 * s, 14 * s, 1.5 * s), up(at, 0, 7 * s, 0), rgb(60, 60, 70), Enum.Material.Metal)
	local board = part(m, "Board", Vector3.new(18 * s, 9 * s, 1 * s), up(at, 0, 18 * s, 0), rgb(255, 80, 120), nil)
	local gui = Instance.new("SurfaceGui")
	gui.Face = Enum.NormalId.Front
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 25
	gui.LightInfluence = 0
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.FredokaOne
	label.TextScaled = true
	label.TextColor3 = Color3.new(1, 1, 1)
	label.TextStrokeTransparency = 0
	label.Text = "+1 CLONE!"
	label.Parent = gui
	gui.Parent = board
end
Builders.Smokestack = function(m, at, s)
	part(m, "Stack", Vector3.new(26 * s, 7 * s, 7 * s), up(at, 0, 13 * s, 0), rgb(150, 90, 60), Enum.Material.Brick, Enum.PartType.Cylinder).CFrame = up(at, 0, 13 * s, 0) * CFrame.Angles(0, 0, math.rad(90))
	part(m, "Band", Vector3.new(1.5 * s, 8 * s, 8 * s), up(at, 0, 24 * s, 0), rgb(40, 40, 45), nil, Enum.PartType.Cylinder).CFrame = up(at, 0, 24 * s, 0) * CFrame.Angles(0, 0, math.rad(90))
	local smoke = Instance.new("ParticleEmitter")
	smoke.Rate = 4
	smoke.Lifetime = NumberRange.new(5, 7)
	smoke.Speed = NumberRange.new(4, 6)
	smoke.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 4), NumberSequenceKeypoint.new(1, 14) })
	smoke.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.4), NumberSequenceKeypoint.new(1, 1) })
	smoke.Color = ColorSequence.new(rgb(90, 90, 95))
	smoke.EmissionDirection = Enum.NormalId.Top
	smoke.Parent = (m:FindFirstChild("Stack") :: Part)
end
Builders.Crates = function(m, at, s)
	part(m, "A", Vector3.new(6 * s, 6 * s, 6 * s), up(at, -3 * s, 3 * s, 0), rgb(190, 140, 70), Enum.Material.Wood)
	part(m, "B", Vector3.new(6 * s, 6 * s, 6 * s), up(at, 3.5 * s, 3 * s, 1 * s), rgb(170, 120, 60), Enum.Material.Wood)
	part(m, "C", Vector3.new(5 * s, 5 * s, 5 * s), up(at, 0, 8.5 * s, 0.5 * s), rgb(205, 155, 80), Enum.Material.Wood)
end
Builders.Pipe = function(m, at, s)
	part(m, "Pipe", Vector3.new(18 * s, 3 * s, 3 * s), up(at, 0, 4 * s, 0), rgb(180, 120, 50), Enum.Material.Metal, Enum.PartType.Cylinder)
	part(m, "Valve", Vector3.new(2 * s, 2 * s, 2 * s), up(at, 0, 6.5 * s, 0), rgb(220, 60, 50), nil, Enum.PartType.Ball)
	part(m, "Support", Vector3.new(1.5 * s, 4 * s, 3 * s), up(at, -6 * s, 2 * s, 0), rgb(70, 70, 75), Enum.Material.Metal)
	part(m, "Support2", Vector3.new(1.5 * s, 4 * s, 3 * s), up(at, 6 * s, 2 * s, 0), rgb(70, 70, 75), Enum.Material.Metal)
end
Builders.Cactus = function(m, at, s)
	local green = rgb(80, 150, 70)
	part(m, "Trunk", Vector3.new(14 * s, 3 * s, 3 * s), up(at, 0, 7 * s, 0), green, Enum.Material.Grass, Enum.PartType.Cylinder).CFrame = up(at, 0, 7 * s, 0) * CFrame.Angles(0, 0, math.rad(90))
	part(m, "ArmA", Vector3.new(6 * s, 2 * s, 2 * s), up(at, -3.5 * s, 8 * s, 0), green, Enum.Material.Grass, Enum.PartType.Cylinder).CFrame = up(at, -3.5 * s, 8 * s, 0) * CFrame.Angles(0, 0, math.rad(90))
	part(m, "ArmB", Vector3.new(5 * s, 2 * s, 2 * s), up(at, 3.5 * s, 10 * s, 0), green, Enum.Material.Grass, Enum.PartType.Cylinder).CFrame = up(at, 3.5 * s, 10 * s, 0) * CFrame.Angles(0, 0, math.rad(90))
end
Builders.Mesa = function(m, at, s)
	part(m, "Base", Vector3.new(18 * s, 12 * s, 16 * s), up(at, 0, 6 * s, 0), rgb(200, 120, 70), Enum.Material.Sandstone)
	part(m, "Cap", Vector3.new(13 * s, 6 * s, 11 * s), up(at, 0, 15 * s, 0), rgb(220, 150, 90), Enum.Material.Sandstone)
end
Builders.Dune = function(m, at, s)
	part(m, "Dune", Vector3.new(26 * s, 12 * s, 18 * s), up(at, 0, 0, 0), rgb(235, 205, 135), Enum.Material.Sand, Enum.PartType.Ball)
end
Builders.IceSpike = function(m, at, s)
	local ice = rgb(150, 220, 255)
	for i = -1, 1 do
		local h = (12 + (i + 1) * 5) * s
		local p = part(m, "Spike", Vector3.new(4 * s, h, 4 * s), up(at, i * 4 * s, h / 2 - 1, i * 1.5 * s) * CFrame.Angles(math.rad(i * 6), math.rad(45), math.rad(i * 8)), ice, Enum.Material.Ice)
		p.Transparency = 0.15
	end
end
Builders.Snowman = function(m, at, s)
	local white = rgb(250, 252, 255)
	part(m, "Bottom", Vector3.new(8 * s, 8 * s, 8 * s), up(at, 0, 4 * s, 0), white, Enum.Material.Snow, Enum.PartType.Ball)
	part(m, "Middle", Vector3.new(6 * s, 6 * s, 6 * s), up(at, 0, 10.5 * s, 0), white, Enum.Material.Snow, Enum.PartType.Ball)
	part(m, "Head", Vector3.new(4.2 * s, 4.2 * s, 4.2 * s), up(at, 0, 15 * s, 0), white, Enum.Material.Snow, Enum.PartType.Ball)
	part(m, "Nose", Vector3.new(0.7 * s, 0.7 * s, 2 * s), up(at, 0, 15 * s, 2.6 * s), rgb(255, 140, 40), nil)
end
Builders.Pine = function(m, at, s)
	part(m, "Trunk", Vector3.new(2 * s, 5 * s, 2 * s), up(at, 0, 2.5 * s, 0), rgb(90, 60, 40), Enum.Material.Wood)
	for i = 0, 2 do
		local w = (13 - i * 4) * s
		part(m, "Layer", Vector3.new(w, 5 * s, w), up(at, 0, (7 + i * 4) * s, 0) * CFrame.Angles(0, math.rad(i * 30), 0), rgb(50, 110, 90), Enum.Material.Grass)
	end
end
Builders.LavaRock = function(m, at, s)
	part(m, "Rock", Vector3.new(14 * s, 11 * s, 12 * s), up(at, 0, 3 * s, 0) * CFrame.Angles(0, 0, math.rad(8)), rgb(45, 38, 40), Enum.Material.Basalt, Enum.PartType.Ball)
	local vein = part(m, "Vein", Vector3.new(1.2 * s, 8 * s, 1.2 * s), up(at, 3 * s, 4 * s, 4.5 * s), rgb(255, 110, 30), nil)
	glow(vein)
end
Builders.LavaPool = function(m, at, s)
	local pool = part(m, "Pool", Vector3.new(0.6, 16 * s, 16 * s), up(at, 0, 0.2, 0) * CFrame.Angles(0, 0, math.rad(90)), rgb(255, 100, 25), nil, Enum.PartType.Cylinder)
	pool.CFrame = up(at, 0, 0.1, 0) * CFrame.Angles(0, 0, math.rad(90))
	glow(pool)
end
Builders.Spire = function(m, at, s)
	part(m, "Spire", Vector3.new(7 * s, 30 * s, 7 * s), up(at, 0, 14 * s, 0) * CFrame.Angles(0, math.rad(45), math.rad(5)), rgb(55, 40, 42), Enum.Material.Basalt)
	local tip = part(m, "Tip", Vector3.new(4 * s, 8 * s, 4 * s), up(at, 0, 31 * s, 0) * CFrame.Angles(0, math.rad(45), math.rad(5)), rgb(255, 120, 40), nil)
	glow(tip)
end
Builders.Asteroid = function(m, at, s)
	local rock = part(m, "Rock", Vector3.new(11 * s, 9 * s, 12 * s), up(at, 0, (14 + (s * 13) % 10) * s, 0) * CFrame.Angles(math.rad(20), math.rad(35), 0), rgb(95, 90, 115), Enum.Material.Slate, Enum.PartType.Ball)
	rock.Name = "Rock"
end
Builders.Crystal = function(m, at, s)
	local colors = { rgb(190, 110, 255), rgb(90, 220, 255), rgb(255, 120, 200) }
	for i = 1, 3 do
		local c = part(m, "Shard", Vector3.new(3.5 * s, (10 + i * 3) * s, 3.5 * s), up(at, (i - 2) * 4 * s, (5 + i * 1.5) * s, (i % 2) * 2 * s) * CFrame.Angles(math.rad(i * 8 - 16), math.rad(i * 40), math.rad(i * 9 - 18)), colors[i] :: Color3, nil)
		glow(c)
	end
end
Builders.Planet = function(m, at, s)
	local planet = part(m, "Planet", Vector3.new(16 * s, 16 * s, 16 * s), up(at, 0, 30 * s, 0), rgb(255, 170, 90), Enum.Material.SmoothPlastic, Enum.PartType.Ball)
	local ring = part(m, "Ring", Vector3.new(0.6 * s, 30 * s, 30 * s), up(at, 0, 30 * s, 0) * CFrame.Angles(0, 0, math.rad(75)), rgb(255, 215, 150), nil, Enum.PartType.Cylinder)
	ring.Transparency = 0.35
	planet.Name = "Planet"
end

--------------------------------------------------------------------------------
-- Zone, hub, arches
--------------------------------------------------------------------------------

local function zoneGround(parent: Instance, zone: number)
	local info = Lane.ZONES[zone]
	local theme = Map.THEMES[zone]
	local length = Map.zoneLength()
	local startZ = Map.zoneStartZ(zone)
	local color = info.color:Lerp(Color3.new(0, 0, 0), theme.groundShade)
	local cf = CFrame.new(Lane.ORIGIN.X, Map.GROUND_TOP - Map.GROUND_THICKNESS / 2, startZ - length / 2)
	local p = part(parent, "Ground", Vector3.new(Map.GROUND_WIDTH, Map.GROUND_THICKNESS, length), cf, color, Enum.Material[theme.material])
	p.CanCollide = true
	p.CanQuery = true
	p.CanTouch = true
end

local function zoneProps(parent: Instance, zone: number)
	local startZ = Map.zoneStartZ(zone)
	local length = Map.zoneLength()
	local scenery = Instance.new("Model")
	scenery.Name = "Scenery"
	for _, prop in Map.propsFor(zone) do
		local build = Builders[prop.kind]
		if build == nil then
			log:Warn("zoneProps", `no builder for prop kind {prop.kind}`, "GEN_000")
			continue
		end
		local m = Instance.new("Model")
		m.Name = prop.kind
		local at = CFrame.new(Lane.ORIGIN.X + prop.side * prop.x, Map.GROUND_TOP, startZ - prop.t * length)
			* CFrame.Angles(0, math.rad(prop.yaw), 0)
		build(m, at, prop.scale)
		m.Parent = scenery
	end
	scenery.Parent = parent
end

-- Archway straddling the lane at world Z, with `title` on a banner facing the approaching player (+Z).
local function arch(parent: Instance, name: string, z: number, title: string, color: Color3, wide: boolean)
	local model = Instance.new("Model")
	model.Name = name
	local x = Lane.ORIGIN.X
	local postX = Map.ARCH_POST_X + if wide then 6 else 0
	local h = Map.ARCH_HEIGHT
	for _, side in { -1, 1 } do
		part(model, "Post", Vector3.new(6, h, 6), CFrame.new(x + side * postX, h / 2, z), color:Lerp(Color3.new(1, 1, 1), 0.2), Enum.Material.Concrete).Name = "Post"
		part(model, "Cap", Vector3.new(8, 2, 8), CFrame.new(x + side * postX, h + 1, z), color, Enum.Material.Metal)
	end
	part(model, "Beam", Vector3.new(postX * 2 + 6, 8, 6), CFrame.new(x, h - 2, z), color, Enum.Material.Concrete)

	local banner = part(model, "Banner", Vector3.new(postX * 2 - 2, 7, 1), CFrame.new(x, h - 2, z + 3.6), rgb(25, 25, 35), nil)
	local gui = Instance.new("SurfaceGui")
	gui.Face = Enum.NormalId.Back
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 30
	gui.LightInfluence = 0
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.FredokaOne
	label.TextScaled = true
	label.TextColor3 = color:Lerp(Color3.new(1, 1, 1), 0.6)
	label.TextStrokeTransparency = 0.3
	label.Text = title
	label.Parent = gui
	gui.Parent = banner
	model.Parent = parent
end

local function buildHub(parent: Instance)
	local hub = Instance.new("Model")
	hub.Name = "Hub"
	local top = Map.GROUND_TOP
	local length = Map.HUB_LENGTH
	-- Grass hub from the lane entrance toward +Z (the spawn at z = 6 sits on it).
	local grass = part(hub, "Ground", Vector3.new(Map.GROUND_WIDTH, Map.GROUND_THICKNESS, length), CFrame.new(Lane.ORIGIN.X, top - Map.GROUND_THICKNESS / 2, Lane.ORIGIN.Z + length / 2), rgb(88, 170, 82), Enum.Material.Grass)
	grass.CanCollide = true
	grass.CanQuery = true
	grass.CanTouch = true

	-- Round plaza under the spawn, with a clone-pad ring.
	local plaza = part(hub, "Plaza", Vector3.new(0.6, 60, 60), CFrame.new(0, top + 0.3, 6) * CFrame.Angles(0, 0, math.rad(90)), rgb(210, 210, 220), Enum.Material.Marble, Enum.PartType.Cylinder)
	plaza.CanCollide = true
	local ring = part(hub, "PlazaRing", Vector3.new(0.7, 48, 48), CFrame.new(0, top + 0.35, 6) * CFrame.Angles(0, 0, math.rad(90)), rgb(90, 200, 255), nil, Enum.PartType.Cylinder)
	ring.Material = Enum.Material.Neon

	-- Path from the plaza into the lane.
	local path = part(hub, "Path", Vector3.new(14, 0.5, 50), CFrame.new(0, top + 0.25, -14), rgb(235, 220, 180), Enum.Material.Cobblestone)
	path.CanCollide = true

	-- Fountain beside the plaza so the spawn has a landmark.
	local fountain = part(hub, "FountainBasin", Vector3.new(3, 22, 22), CFrame.new(-50, top + 1.5, 24) * CFrame.Angles(0, 0, math.rad(90)), rgb(180, 180, 195), Enum.Material.Concrete, Enum.PartType.Cylinder)
	fountain.CanCollide = true
	part(hub, "FountainWater", Vector3.new(2, 18, 18), CFrame.new(-50, top + 2.4, 24) * CFrame.Angles(0, 0, math.rad(90)), rgb(80, 170, 255), Enum.Material.Glass, Enum.PartType.Cylinder).Transparency = 0.3
	part(hub, "FountainSpout", Vector3.new(10, 3, 3), CFrame.new(-50, top + 7, 24), rgb(170, 170, 185), Enum.Material.Concrete, Enum.PartType.Cylinder).CFrame = CFrame.new(-50, top + 7, 24) * CFrame.Angles(0, 0, math.rad(90))

	-- A few hub trees and lamps for scale and the "backyard" feel.
	local rng = Random.new(1)
	for i = 1, 14 do
		local side = if i % 2 == 0 then 1 else -1
		local m = Instance.new("Model")
		m.Name = "HubTree"
		local at = CFrame.new(side * rng:NextNumber(48, 150), top, Lane.ORIGIN.Z + rng:NextNumber(20, length - 10)) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0)
		Builders.Tree(m, at, rng:NextNumber(0.9, 1.4))
		m.Parent = hub
	end
	for i = -1, 1, 2 do
		local m = Instance.new("Model")
		m.Name = "HubLamp"
		Builders.Lamp(m, CFrame.new(i * 11, top, -2), 1)
		m.Parent = hub
	end
	hub.Parent = parent
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function MapService.Init(self: MapService)
	local folder = Instance.new("Folder")
	folder.Name = "Map"

	buildHub(folder)
	-- The game's gate: one arch at the lane entrance.
	arch(folder, "StartArch", Lane.ORIGIN.Z + 4, "+1 CLONE ARMY", rgb(60, 140, 230), true)

	for zone, info in Lane.ZONES do
		local zoneFolder = Instance.new("Model")
		zoneFolder.Name = `Zone{zone}Map`
		zoneGround(zoneFolder, zone)
		zoneProps(zoneFolder, zone)
		-- Entrance arch of every zone after the first stands where the previous boss gate was.
		if zone > 1 then
			arch(zoneFolder, "EntranceArch", Map.zoneStartZ(zone) - 4, `ZONE {zone}: {string.upper(info.name)}`, info.color, false)
		end
		zoneFolder.Parent = folder
	end

	folder.Parent = workspace
	self._maid:Give(folder)
end

function MapService.Start(_self: MapService) end

function MapService.Destroy(self: MapService)
	self._maid:Clean()
end

return MapService.new()
