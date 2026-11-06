--!strict
--[[
	MapService (ServerScriptService.Services)
	Builds the world around the barricade lane, styled after +1 Anime Eyes (References/Games/Plus1-Anime-Eyes):
	- every zone is a floating, studded island in open sky (coloured top, dirt layer, rocky root); no baseplate
	- lane edges get a dark trim and stone lanterns; every zone entrance gets a red torii gate with its name
	- voxel scenery per zone theme on the island strips beside the lane; a hub island with the start gate
	Also registers collision groups so wall debris lands on the floor but never blocks characters.
	Static, anchored, non-colliding scenery only (island tops collide); no gameplay state, no remotes.
	Placement comes from MapConfig (pure, specced); this file only turns those rows into parts.
	Standards: System/Luau-Architecture, System/Memory-Management (map folder + connections in the maid).
]]

local PhysicsService = game:GetService("PhysicsService")
local Players = game:GetService("Players")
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

local function rgb(r: number, g: number, b: number): Color3
	return Color3.fromRGB(r, g, b)
end

-- Scenery part: anchored, no collision/query/touch.
local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material?, shape: Enum.PartType?): Part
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
	p.Material = material or Enum.Material.Plastic
	if shape then
		p.Shape = shape
	end
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

-- LEGO-style studs on the top face (reference: every surface is studded). Needs Plastic.
local function studs(p: Part): Part
	p.Material = Enum.Material.Plastic
	p.TopSurface = Enum.SurfaceType.Studs
	return p
end

local function solid(p: Part): Part
	p.CanCollide = true
	p.CanQuery = true
	return p
end

local function glow(p: Part, range: number?)
	p.Material = Enum.Material.Neon
	local l = Instance.new("PointLight")
	l.Range = range or 20
	l.Brightness = 1.5
	l.Color = p.Color
	l.Parent = p
end

local function label(p: Part, face: Enum.NormalId, text: string, color: Color3, pps: number?)
	local gui = Instance.new("SurfaceGui")
	gui.Face = face
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = pps or 30
	gui.LightInfluence = 0
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Size = UDim2.fromScale(1, 1)
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = color
	t.TextStrokeTransparency = 0
	t.Text = text
	t.Parent = gui
	gui.Parent = p
end

--------------------------------------------------------------------------------
-- Voxel prop builders. `at` = ground-level base CFrame (yaw applied); s = scale.
-- Each stays within ~12 studs half-width at s = 1 (MapConfig.CLEARANCE/SPREAD assume this).
--------------------------------------------------------------------------------

type Builder = (m: Model, at: CFrame, s: number) -> ()

local Builders: { [string]: Builder } = {}

local function up(at: CFrame, x: number, y: number, z: number): CFrame
	return at * CFrame.new(x, y, z)
end

-- Blocky tree: square trunk, two stacked leaf cubes (reference voxel trees).
Builders.Tree = function(m, at, s)
	part(m, "Trunk", Vector3.new(3, 9, 3) * s, up(at, 0, 4.5 * s, 0), rgb(140, 85, 45))
	studs(part(m, "Leaves", Vector3.new(14, 8, 14) * s, up(at, 0, 12 * s, 0), rgb(60, 185, 60)))
	studs(part(m, "Top", Vector3.new(8, 5, 8) * s, up(at, 0, 18.5 * s, 0), rgb(90, 210, 70)))
end
-- Stepped voxel hill (reference: terraced green blocks).
Builders.Hill = function(m, at, s)
	for i = 0, 3 do
		local w = (22 - i * 5) * s
		studs(part(m, "Step", Vector3.new(w, 4 * s, w), up(at, 0, (2 + i * 4) * s, 0), if i % 2 == 0 then rgb(90, 200, 60) else rgb(70, 175, 50)))
	end
end
Builders.Fence = function(m, at, s)
	for i = -2, 2 do
		studs(part(m, "Post", Vector3.new(1.4, 6, 1.4) * s, up(at, i * 2.6 * s, 3 * s, 0), rgb(250, 245, 235)))
	end
	part(m, "Rail", Vector3.new(12, 1, 0.8) * s, up(at, 0, 4 * s, 0), rgb(240, 235, 225))
end
Builders.Flowers = function(m, at, s)
	local colors = { rgb(255, 90, 150), rgb(255, 220, 60), rgb(170, 110, 255), rgb(255, 255, 255) }
	for i = 1, 6 do
		local x, z = ((i % 3) - 1) * 3.5 * s, (math.floor((i - 1) / 3) - 0.5) * 3.5 * s
		part(m, "Stem", Vector3.new(0.6, 2, 0.6) * s, up(at, x, 1 * s, z), rgb(60, 150, 60))
		studs(part(m, "Bloom", Vector3.new(2, 2, 2) * s, up(at, x, 2.8 * s, z), colors[(i % 4) + 1] :: Color3))
	end
end
Builders.Doghouse = function(m, at, s)
	studs(part(m, "Body", Vector3.new(8, 6, 8) * s, up(at, 0, 3 * s, 0), rgb(220, 70, 60)))
	studs(part(m, "Roof", Vector3.new(10, 2, 10) * s, up(at, 0, 7 * s, 0), rgb(120, 60, 40)))
	part(m, "Door", Vector3.new(3, 3.5, 0.4) * s, up(at, 0, 1.75 * s, 4.05 * s), rgb(30, 20, 20))
end
Builders.House = function(m, at, s)
	studs(part(m, "Walls", Vector3.new(14, 9, 12) * s, up(at, 0, 4.5 * s, 0), rgb(255, 235, 200)))
	-- Stepped roof instead of wedges (voxel style).
	studs(part(m, "Roof1", Vector3.new(16, 2, 14) * s, up(at, 0, 10 * s, 0), rgb(225, 70, 70)))
	studs(part(m, "Roof2", Vector3.new(12, 2, 10) * s, up(at, 0, 12 * s, 0), rgb(205, 55, 55)))
	studs(part(m, "Roof3", Vector3.new(8, 2, 6) * s, up(at, 0, 14 * s, 0), rgb(185, 45, 45)))
	part(m, "Door", Vector3.new(2.5, 5, 0.4) * s, up(at, 0, 2.5 * s, 6.05 * s), rgb(110, 65, 35))
	part(m, "Window", Vector3.new(3, 3, 0.4) * s, up(at, 4.5 * s, 5.5 * s, 6.05 * s), rgb(150, 220, 255), Enum.Material.Glass)
end
Builders.Mailbox = function(m, at, s)
	part(m, "Post", Vector3.new(0.8, 4, 0.8) * s, up(at, 0, 2 * s, 0), rgb(140, 85, 45))
	studs(part(m, "Box", Vector3.new(2, 1.6, 3) * s, up(at, 0, 4.6 * s, 0), rgb(50, 110, 230)))
	part(m, "Flag", Vector3.new(0.2, 1.4, 0.6) * s, up(at, 1.1 * s, 5.2 * s, 0.6 * s), rgb(230, 40, 40))
end
Builders.Skyscraper = function(m, at, s)
	local h = (40 + (s * 37) % 30) * s
	local colors = { rgb(80, 150, 255), rgb(255, 120, 200), rgb(120, 230, 200) }
	local c = colors[(math.floor(s * 10) % 3) + 1] :: Color3
	studs(part(m, "Tower", Vector3.new(16, h, 16) * Vector3.new(s, 1, s), up(at, 0, h / 2, 0), rgb(70, 75, 95)))
	for i = 1, math.floor(h / 8) - 1 do
		part(m, "Windows", Vector3.new(16.3 * s, 2, 16.3 * s), up(at, 0, i * 8, 0), c, Enum.Material.Neon)
	end
	studs(part(m, "Roof", Vector3.new(10, 3, 10) * s, up(at, 0, h + 1.5, 0), rgb(50, 55, 70)))
end
Builders.Lamp = function(m, at, s)
	part(m, "Pole", Vector3.new(1, 16, 1) * s, up(at, 0, 8 * s, 0), rgb(50, 55, 65), Enum.Material.Metal)
	glow(part(m, "Bulb", Vector3.new(2.6, 2.6, 2.6) * s, up(at, 0, 17 * s, 0), rgb(255, 235, 150)), 30)
end
Builders.Billboard = function(m, at, s)
	part(m, "Leg", Vector3.new(1.5, 14, 1.5) * s, up(at, 0, 7 * s, 0), rgb(60, 60, 70), Enum.Material.Metal)
	local board = studs(part(m, "Board", Vector3.new(18, 9, 1) * s, up(at, 0, 18 * s, 0), rgb(255, 60, 140)))
	label(board, Enum.NormalId.Front, "+1 CLONE!", Color3.new(1, 1, 1), 25)
	label(board, Enum.NormalId.Back, "+1 CLONE!", Color3.new(1, 1, 1), 25)
end
Builders.Smokestack = function(m, at, s)
	studs(part(m, "Base", Vector3.new(10, 4, 10) * s, up(at, 0, 2 * s, 0), rgb(80, 80, 90)))
	local stack = part(m, "Stack", Vector3.new(6, 24, 6) * s, up(at, 0, 16 * s, 0), rgb(200, 100, 55), Enum.Material.Brick)
	studs(part(m, "Band", Vector3.new(7, 2, 7) * s, up(at, 0, 26 * s, 0), rgb(40, 40, 45)))
	local smoke = Instance.new("ParticleEmitter")
	smoke.Rate = 4
	smoke.Lifetime = NumberRange.new(5, 7)
	smoke.Speed = NumberRange.new(4, 6)
	smoke.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 4), NumberSequenceKeypoint.new(1, 14) })
	smoke.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.4), NumberSequenceKeypoint.new(1, 1) })
	smoke.Color = ColorSequence.new(rgb(90, 90, 95))
	smoke.EmissionDirection = Enum.NormalId.Top
	smoke.Parent = stack
end
Builders.Crates = function(m, at, s)
	studs(part(m, "A", Vector3.new(6, 6, 6) * s, up(at, -3 * s, 3 * s, 0), rgb(220, 160, 70)))
	studs(part(m, "B", Vector3.new(6, 6, 6) * s, up(at, 3.5 * s, 3 * s, 1 * s), rgb(200, 140, 60)))
	studs(part(m, "C", Vector3.new(5, 5, 5) * s, up(at, 0, 8.5 * s, 0.5 * s), rgb(240, 180, 90)))
end
Builders.Pipe = function(m, at, s)
	part(m, "Pipe", Vector3.new(18, 3, 3) * s, up(at, 0, 5 * s, 0), rgb(255, 190, 40), Enum.Material.Metal, Enum.PartType.Cylinder)
	studs(part(m, "Valve", Vector3.new(2, 2, 2) * s, up(at, 0, 7.5 * s, 0), rgb(230, 50, 50)))
	studs(part(m, "SupportA", Vector3.new(2, 4, 3) * s, up(at, -6 * s, 2 * s, 0), rgb(70, 70, 80)))
	studs(part(m, "SupportB", Vector3.new(2, 4, 3) * s, up(at, 6 * s, 2 * s, 0), rgb(70, 70, 80)))
end
Builders.Cactus = function(m, at, s)
	local green = rgb(70, 170, 70)
	studs(part(m, "Trunk", Vector3.new(3, 13, 3) * s, up(at, 0, 6.5 * s, 0), green))
	part(m, "ArmLBase", Vector3.new(3, 2, 2) * s, up(at, -3 * s, 6 * s, 0), green)
	studs(part(m, "ArmL", Vector3.new(2, 5, 2) * s, up(at, -4 * s, 8.5 * s, 0), green))
	part(m, "ArmRBase", Vector3.new(3, 2, 2) * s, up(at, 3 * s, 8 * s, 0), green)
	studs(part(m, "ArmR", Vector3.new(2, 4, 2) * s, up(at, 4 * s, 10 * s, 0), green))
	studs(part(m, "Flower", Vector3.new(1.4, 1, 1.4) * s, up(at, 0, 13.5 * s, 0), rgb(255, 90, 150)))
end
-- Stepped pyramid (reference desert stage).
Builders.Pyramid = function(m, at, s)
	for i = 0, 4 do
		local w = (22 - i * 4.4) * s
		studs(part(m, "Step", Vector3.new(w, 4 * s, w), up(at, 0, (2 + i * 4) * s, 0), if i % 2 == 0 then rgb(240, 200, 110) else rgb(225, 180, 95)))
	end
	glow(part(m, "Cap", Vector3.new(2, 2, 2) * s, up(at, 0, 21 * s, 0), rgb(255, 220, 80)))
end
Builders.Mesa = function(m, at, s)
	studs(part(m, "Base", Vector3.new(18, 10, 14) * s, up(at, 0, 5 * s, 0), rgb(215, 120, 70)))
	studs(part(m, "Cap", Vector3.new(12, 6, 9) * s, up(at, 0, 13 * s, 0), rgb(235, 150, 90)))
end
Builders.IceSpike = function(m, at, s)
	for i = -1, 1 do
		local h = (12 + (i + 1) * 5) * s
		local p = part(m, "Spike", Vector3.new(4, h, 4) * Vector3.new(s, 1, s), up(at, i * 4 * s, h / 2 - 1, i * 1.5 * s) * CFrame.Angles(math.rad(i * 6), math.rad(45), math.rad(i * 8)), rgb(150, 225, 255), Enum.Material.Ice)
		p.Transparency = 0.1
	end
end
Builders.Snowman = function(m, at, s)
	local white = rgb(250, 252, 255)
	studs(part(m, "Bottom", Vector3.new(8, 7, 8) * s, up(at, 0, 3.5 * s, 0), white))
	studs(part(m, "Middle", Vector3.new(6, 5, 6) * s, up(at, 0, 9.5 * s, 0), white))
	studs(part(m, "Head", Vector3.new(4.5, 4.5, 4.5) * s, up(at, 0, 14.25 * s, 0), white))
	part(m, "Nose", Vector3.new(0.8, 0.8, 2) * s, up(at, 0, 14.25 * s, 2.9 * s), rgb(255, 140, 40))
	studs(part(m, "Hat", Vector3.new(3.5, 3, 3.5) * s, up(at, 0, 18 * s, 0), rgb(30, 30, 40)))
end
Builders.Pine = function(m, at, s)
	part(m, "Trunk", Vector3.new(2, 5, 2) * s, up(at, 0, 2.5 * s, 0), rgb(110, 70, 45))
	for i = 0, 3 do
		local w = (14 - i * 3.5) * s
		studs(part(m, "Layer", Vector3.new(w, 4 * s, w), up(at, 0, (6.5 + i * 4) * s, 0), if i % 2 == 0 then rgb(240, 250, 255) else rgb(60, 140, 110)))
	end
end
Builders.LavaRock = function(m, at, s)
	studs(part(m, "Rock", Vector3.new(14, 8, 12) * s, up(at, 0, 4 * s, 0), rgb(55, 40, 45)))
	studs(part(m, "Rock2", Vector3.new(8, 6, 7) * s, up(at, 1 * s, 11 * s, -1 * s), rgb(70, 50, 55)))
	glow(part(m, "Vein", Vector3.new(14.2, 1, 1.2) * s, up(at, 0, 5 * s, 2 * s), rgb(255, 110, 30)))
end
Builders.LavaPool = function(m, at, s)
	studs(part(m, "Rim", Vector3.new(18, 2, 18) * s, up(at, 0, 1 * s, 0), rgb(60, 40, 45)))
	glow(part(m, "Lava", Vector3.new(14, 0.4, 14) * s, up(at, 0, 2.1 * s, 0), rgb(255, 100, 25)), 30)
end
Builders.Spire = function(m, at, s)
	for i = 0, 4 do
		local w = (8 - i * 1.3) * s
		studs(part(m, "Spire", Vector3.new(w, 6 * s, w), up(at, 0, (3 + i * 6) * s, 0), rgb(65 - i * 3, 45, 50)))
	end
	glow(part(m, "Tip", Vector3.new(2.5, 3, 2.5) * s, up(at, 0, 32 * s, 0), rgb(255, 120, 40)))
end
Builders.Asteroid = function(m, at, s)
	local y = (16 + (s * 13) % 10) * s
	studs(part(m, "Rock", Vector3.new(10, 8, 11) * s, up(at, 0, y, 0) * CFrame.Angles(math.rad(15), math.rad(30), 0), rgb(110, 100, 140)))
	studs(part(m, "Chunk", Vector3.new(5, 4, 5) * s, up(at, 4 * s, y + 6 * s, 3 * s) * CFrame.Angles(0, math.rad(20), math.rad(25)), rgb(130, 120, 160)))
end
Builders.Crystal = function(m, at, s)
	local colors = { rgb(190, 110, 255), rgb(90, 220, 255), rgb(255, 120, 200) }
	for i = 1, 3 do
		glow(part(m, "Shard", Vector3.new(3.5, 10 + i * 3, 3.5) * Vector3.new(s, s, s), up(at, (i - 2) * 4 * s, (5 + i * 1.5) * s, (i % 2) * 2 * s) * CFrame.Angles(math.rad(i * 8 - 16), math.rad(45), math.rad(i * 9 - 18)), colors[i] :: Color3))
	end
end
Builders.Planet = function(m, at, s)
	part(m, "Planet", Vector3.new(16, 16, 16) * s, up(at, 0, 30 * s, 0), rgb(255, 170, 90), Enum.Material.SmoothPlastic, Enum.PartType.Ball)
	local ring = part(m, "Ring", Vector3.new(0.6, 28, 28) * s, up(at, 0, 30 * s, 0) * CFrame.Angles(0, 0, math.rad(75)), rgb(255, 215, 150), Enum.Material.Neon, Enum.PartType.Cylinder)
	ring.Transparency = 0.35
end

--------------------------------------------------------------------------------
-- Islands, lanterns, gates
--------------------------------------------------------------------------------

-- Layered floating island: studded top (collides), dirt layer, narrower rocky root.
local function island(parent: Instance, name: string, centerZ: number, length: number, theme: Map.Theme)
	local x, top, w = Lane.ORIGIN.X, Map.ISLAND_TOP, Map.ISLAND_WIDTH
	local m = Instance.new("Model")
	m.Name = name
	solid(studs(part(m, "Top", Vector3.new(w, Map.TOP_THICKNESS, length), CFrame.new(x, top - Map.TOP_THICKNESS / 2, centerZ), theme.top)))
	local sideY = top - Map.TOP_THICKNESS - Map.SIDE_THICKNESS / 2
	part(m, "Dirt", Vector3.new(w - 2, Map.SIDE_THICKNESS, length - 2), CFrame.new(x, sideY, centerZ), theme.side)
	local rootY = top - Map.TOP_THICKNESS - Map.SIDE_THICKNESS - Map.ROOT_THICKNESS / 2
	local inset = Map.ROOT_INSET
	part(m, "Root", Vector3.new(w - inset * 2, Map.ROOT_THICKNESS, math.max(length - inset * 2, 10)), CFrame.new(x, rootY, centerZ), theme.root, Enum.Material.Slate)
	m.Parent = parent
end

local function stoneLantern(parent: Instance, cf: CFrame)
	local m = Instance.new("Model")
	m.Name = "Lantern"
	local stone = rgb(185, 180, 170)
	studs(part(m, "Base", Vector3.new(4, 1.5, 4), cf * CFrame.new(0, 0.75, 0), stone))
	part(m, "Pillar", Vector3.new(1.6, 5, 1.6), cf * CFrame.new(0, 4, 0), stone)
	glow(part(m, "Light", Vector3.new(3, 2.6, 3), cf * CFrame.new(0, 7.8, 0), rgb(255, 240, 170)), 18)
	studs(part(m, "Cap", Vector3.new(4.6, 1.2, 4.6), cf * CFrame.new(0, 9.7, 0), stone))
	m.Parent = parent
end

-- Low trim along both lane edges plus lantern pairs midway between walls.
local function laneDressing(parent: Instance, zone: number, theme: Map.Theme)
	local length = Map.zoneLength()
	local startZ = Map.zoneStartZ(zone)
	local x = Lane.ORIGIN.X
	for _, side in { -1, 1 } do
		studs(part(parent, "Trim", Vector3.new(2, 1.5, length), CFrame.new(x + side * (Lane.WIDTH / 2 + 1), 0.75, startZ - length / 2), theme.trim))
	end
	for _, z in Map.lanternZs(zone) do
		for _, side in { -1, 1 } do
			stoneLantern(parent, CFrame.new(x + side * Map.LANTERN_X, 0, z))
		end
	end
end

-- Red torii gate straddling the lane at world Z, with `title` on a plaque facing the approaching player (+Z).
local function torii(parent: Instance, name: string, z: number, title: string, accent: Color3)
	local m = Instance.new("Model")
	m.Name = name
	local x, px, h = Lane.ORIGIN.X, Map.GATE_POST_X, Map.GATE_HEIGHT
	local red, black = rgb(225, 35, 35), rgb(30, 25, 30)
	for _, side in { -1, 1 } do
		studs(part(m, "Foot", Vector3.new(6, 3, 6), CFrame.new(x + side * px, 1.5, z), black))
		part(m, "Post", Vector3.new(4, h, 4), CFrame.new(x + side * px, h / 2, z), red)
	end
	part(m, "TieBeam", Vector3.new(px * 2 + 4, 3, 3), CFrame.new(x, h - 10, z), red)
	studs(part(m, "TopBeam", Vector3.new(px * 2 + 16, 3, 5), CFrame.new(x, h + 1.5, z), red))
	studs(part(m, "Cap", Vector3.new(px * 2 + 20, 2, 6), CFrame.new(x, h + 4, z), black))
	part(m, "Strut", Vector3.new(2, 7, 2), CFrame.new(x, h - 5, z), red)
	local plaque = part(m, "Plaque", Vector3.new(px * 1.6, 6, 1), CFrame.new(x, h - 4.5, z + 2.2), black)
	label(plaque, Enum.NormalId.Back, title, accent:Lerp(Color3.new(1, 1, 1), 0.5))
	m.Parent = parent
end

local function buildHub(parent: Instance)
	local hub = Instance.new("Model")
	hub.Name = "Hub"
	local length = Map.HUB_LENGTH
	local centerZ = Lane.ORIGIN.Z + length / 2
	local theme = Map.THEMES[1]
	island(hub, "HubIsland", centerZ, length, theme)

	-- Invisible fence round the hub edge (the lane side stays open). Keeps players from walking off.
	local w, wallH = Map.ISLAND_WIDTH, Map.HUB_WALL_HEIGHT
	local function fence(size: Vector3, pos: Vector3)
		local p = solid(part(hub, "Fence", size, CFrame.new(pos), Color3.new(1, 1, 1)))
		p.Transparency = 1
		p.CanQuery = false
	end
	fence(Vector3.new(2, wallH, length), Vector3.new(-w / 2 - 1, wallH / 2, centerZ))
	fence(Vector3.new(2, wallH, length), Vector3.new(w / 2 + 1, wallH / 2, centerZ))
	fence(Vector3.new(w, wallH, 2), Vector3.new(0, wallH / 2, Lane.ORIGIN.Z + length + 1))
	-- Lane side: close the island edge either side of the lane mouth.
	local edge = (w - Lane.WIDTH) / 2
	fence(Vector3.new(edge, wallH, 2), Vector3.new(-(Lane.WIDTH / 2 + edge / 2), wallH / 2, Lane.ORIGIN.Z - 1))
	fence(Vector3.new(edge, wallH, 2), Vector3.new(Lane.WIDTH / 2 + edge / 2, wallH / 2, Lane.ORIGIN.Z - 1))

	-- Spawn plaza: studded purple square with a glowing clone-pad ring (reference start pad).
	solid(studs(part(hub, "Plaza", Vector3.new(44, 1, 44), CFrame.new(0, 0.3, 6), theme.path)))
	studs(part(hub, "PlazaTrim", Vector3.new(48, 0.8, 48), CFrame.new(0, 0.2, 6), theme.trim))
	-- Ring = neon disc with a plaza-coloured disc on top, leaving a 2-stud glowing band.
	glow(part(hub, "CloneRing", Vector3.new(0.2, 30, 30), CFrame.new(0, 0.85, 6) * CFrame.Angles(0, 0, math.rad(90)), rgb(90, 230, 255), nil, Enum.PartType.Cylinder), 30)
	part(hub, "CloneRingInner", Vector3.new(0.2, 26, 26), CFrame.new(0, 0.9, 6) * CFrame.Angles(0, 0, math.rad(90)), theme.path, nil, Enum.PartType.Cylinder)
	-- Path from the plaza into the lane, lined with lanterns.
	solid(studs(part(hub, "Path", Vector3.new(Lane.WIDTH, 1, 20), CFrame.new(0, 0.3, Lane.ORIGIN.Z + 10), theme.path)))
	for _, side in { -1, 1 } do
		stoneLantern(hub, CFrame.new(side * 26, 0, -10))
		stoneLantern(hub, CFrame.new(side * 26, 0, 22))
	end

	-- Voxel scenery round the hub.
	local rng = Random.new(1)
	for i = 1, 16 do
		local side = if i % 2 == 0 then 1 else -1
		local m = Instance.new("Model")
		local kind = if i % 4 == 0 then "Hill" else "Tree"
		m.Name = `Hub{kind}`
		local at = CFrame.new(side * rng:NextNumber(36, 62), Map.ISLAND_TOP, Lane.ORIGIN.Z + rng:NextNumber(12, length - 12))
			* CFrame.Angles(0, rng:NextInteger(0, 3) * math.pi / 2, 0)
		Builders[kind](m, at, rng:NextNumber(0.9, 1.2))
		m.Parent = hub
	end
	-- Small floating islets off the hub edge, for the "worlds in the sky" read.
	for i, pos in { Vector3.new(-115, -12, 40), Vector3.new(120, 6, 80), Vector3.new(-100, 14, 120) } do
		local islet = Instance.new("Model")
		islet.Name = `Islet{i}`
		studs(part(islet, "Top", Vector3.new(26, 4, 26), CFrame.new(pos), theme.top))
		part(islet, "Dirt", Vector3.new(22, 8, 22), CFrame.new(pos - Vector3.new(0, 6, 0)), theme.side)
		part(islet, "Root", Vector3.new(12, 8, 12), CFrame.new(pos - Vector3.new(0, 14, 0)), theme.root, Enum.Material.Slate)
		Builders.Tree(islet, CFrame.new(pos + Vector3.new(0, 2, 0)), 1)
		islet.Parent = hub
	end
	hub.Parent = parent
end

--------------------------------------------------------------------------------
-- Collision groups
--------------------------------------------------------------------------------

local function setCharacterGroup(character: Model)
	local function apply(d: Instance)
		if d:IsA("BasePart") then
			d.CollisionGroup = Map.CHARACTER_GROUP
		end
	end
	for _, d in character:GetDescendants() do
		apply(d)
	end
	-- Disconnects itself when the character is destroyed on respawn/leave.
	character.DescendantAdded:Connect(apply)
end

function MapService._setupCollision(self: MapService)
	for _, group in { Map.DEBRIS_GROUP, Map.CHARACTER_GROUP } do
		if not PhysicsService:IsCollisionGroupRegistered(group) then
			PhysicsService:RegisterCollisionGroup(group)
		end
	end
	PhysicsService:CollisionGroupSetCollidable(Map.DEBRIS_GROUP, Map.CHARACTER_GROUP, false)
	PhysicsService:CollisionGroupSetCollidable(Map.DEBRIS_GROUP, Map.DEBRIS_GROUP, false)

	local function onPlayer(player: Player)
		if player.Character then
			setCharacterGroup(player.Character)
		end
		self._maid:Give(player.CharacterAdded:Connect(setCharacterGroup))
	end
	self._maid:Give(Players.PlayerAdded:Connect(onPlayer))
	for _, player in Players:GetPlayers() do
		onPlayer(player)
	end
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function MapService.Init(self: MapService)
	local folder = Instance.new("Folder")
	folder.Name = "Map"

	buildHub(folder)
	torii(folder, "StartGate", Lane.ORIGIN.Z - 4, "+1 CLONE ARMY", rgb(255, 220, 80))

	local length = Map.zoneLength()
	for zone, info in Lane.ZONES do
		local theme = Map.THEMES[zone]
		local startZ = Map.zoneStartZ(zone)
		local zoneModel = Instance.new("Model")
		zoneModel.Name = `Zone{zone}Map`
		island(zoneModel, "Island", startZ - length / 2, length, theme)
		laneDressing(zoneModel, zone, theme)

		local scenery = Instance.new("Model")
		scenery.Name = "Scenery"
		for _, prop in Map.propsFor(zone) do
			local build = Builders[prop.kind]
			if build == nil then
				log:Warn("Init", `no builder for prop kind {prop.kind}`, "GEN_000")
				continue
			end
			local m = Instance.new("Model")
			m.Name = prop.kind
			local at = CFrame.new(Lane.ORIGIN.X + prop.side * prop.x, Map.ISLAND_TOP, startZ - prop.t * length)
				* CFrame.Angles(0, math.rad(prop.yaw), 0)
			build(m, at, prop.scale)
			m.Parent = scenery
		end
		scenery.Parent = zoneModel

		if zone > 1 then
			torii(zoneModel, "Gate", startZ - 4, `ZONE {zone}: {string.upper(info.name)}`, info.color)
		end
		zoneModel.Parent = folder
	end

	folder.Parent = workspace
	self._maid:Give(folder)
end

function MapService.Start(self: MapService)
	self:_setupCollision()
end

function MapService.Destroy(self: MapService)
	self._maid:Clean()
end

return MapService.new()
