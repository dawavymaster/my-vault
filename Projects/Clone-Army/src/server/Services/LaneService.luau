--!strict
--[[
	LaneService (ServerScriptService.Services)
	Builds the barricade lane (shared geometry) and owns wall breaking: every CHECK_INTERVAL it
	looks at each player's NEXT wall only; if they stand within reach and their Army Power covers
	the wall's HP, the wall breaks for that player, coins are paid and progress advances.
	Walls are per-player progress on shared parts: the client hides walls it has broken (local
	CanCollide off lets its own character through; character physics is client-owned).

	No client remote: the server reads the character position itself (Security-Standards §1.1).
	Standards: System/Luau-Architecture, System/Security-Standards §1, §3 (range check, atomic
	check + apply), System/Memory-Management (lane folder in the service maid; loop exits with it).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Map = require(ReplicatedStorage:WaitForChild("MapConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local DataService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("DataService"))
local PetService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("PetService"))
local TelemetryService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("TelemetryService"))

local log = Logger.new("LaneService")

local CHECK_INTERVAL = 0.2
local FLOOR_THICKNESS = 2
local SIDE_HEIGHT = 40
local SIDE_THICKNESS = 2

type Fields = {
	_maid: Maid.Maid,
	_folder: Folder?,
	_state: RemoteEvent?,
}

local LaneService = {}
LaneService.__index = LaneService

export type LaneService = typeof(setmetatable({} :: Fields, LaneService))

function LaneService.new(): LaneService
	local self: Fields = { _maid = Maid.new(), _folder = nil, _state = nil }
	return setmetatable(self, LaneService)
end

--------------------------------------------------------------------------------
-- Geometry
--------------------------------------------------------------------------------

local function makePart(name: string, size: Vector3, cf: CFrame, color: Color3, parent: Instance): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = Enum.Material.SmoothPlastic
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function addLabel(wall: Part, text: string, sub: string)
	local gui = Instance.new("SurfaceGui")
	gui.Name = "Label"
	gui.Face = Enum.NormalId.Back -- Back = +Z on an unrotated part: the side the player approaches from
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 20
	gui.LightInfluence = 0
	local title = Instance.new("TextLabel")
	title.Name = "Hp"
	title.BackgroundTransparency = 1
	title.Size = UDim2.fromScale(1, 0.5)
	title.Position = UDim2.fromScale(0, 0.15)
	title.Font = Enum.Font.FredokaOne
	title.TextScaled = true
	title.TextColor3 = Color3.new(1, 1, 1)
	title.TextStrokeTransparency = 0
	title.Text = text
	title.Parent = gui
	local subtitle = title:Clone()
	subtitle.Name = "Sub"
	subtitle.Size = UDim2.fromScale(1, 0.2)
	subtitle.Position = UDim2.fromScale(0, 0.65)
	subtitle.Text = sub
	subtitle.Parent = gui
	gui.Parent = wall
end

local function buildLane(): Folder
	local folder = Instance.new("Folder")
	folder.Name = "Lane"
	local o = Lane.ORIGIN
	local perZone = Lane.WALLS_PER_ZONE * Lane.SPACING + Lane.ZONE_GAP

	for zone, info in Lane.ZONES do
		local zoneFolder = Instance.new("Folder")
		zoneFolder.Name = `Zone{zone}`
		zoneFolder.Parent = folder

		-- Floor slab for the whole zone (from the previous boss gate to this boss gate).
		local startZ = o.Z - (zone - 1) * perZone
		local length = perZone
		local floorCf = CFrame.new(o.X, o.Y - FLOOR_THICKNESS / 2 + 0.05, startZ - length / 2)
		-- Studded path colour from the zone's map theme (reference: +1 Anime Eyes purple stage path).
		local floor = makePart("Floor", Vector3.new(Lane.WIDTH, FLOOR_THICKNESS, length), floorCf, Map.THEMES[zone].path, zoneFolder)
		floor.Material = Enum.Material.Plastic
		floor.TopSurface = Enum.SurfaceType.Studs

		-- Side barriers so walls can't be walked around.
		for side = -1, 1, 2 do
			local x = o.X + side * (Lane.WIDTH / 2 + SIDE_THICKNESS / 2)
			local rail = makePart(
				`Side{if side < 0 then "L" else "R"}`,
				Vector3.new(SIDE_THICKNESS, SIDE_HEIGHT, length),
				CFrame.new(x, o.Y + SIDE_HEIGHT / 2, startZ - length / 2),
				info.color,
				zoneFolder
			)
			-- Invisible: MapService draws a low trim + lanterns instead; the rail still stops walking round walls.
			rail.Transparency = 1
		end

		for wall = 1, Lane.WALLS_PER_ZONE do
			local boss = Lane.isBoss(wall)
			local height = if boss then Lane.BOSS_HEIGHT else Lane.WALL_HEIGHT
			local z = Lane.wallZ(zone, wall)
			-- Unrotated: the part's Back face points +Z, toward the approaching player (label face).
			local cf = CFrame.new(o.X, o.Y + height / 2, z)
			local color = if boss then Color3.fromRGB(200, 40, 40) else info.color
			local part = makePart(`Wall{wall}`, Vector3.new(Lane.WIDTH, height, Lane.WALL_THICKNESS), cf, color, zoneFolder)
			part.Material = if boss then Enum.Material.DiamondPlate else Enum.Material.Brick
			part:SetAttribute("Zone", zone)
			part:SetAttribute("Wall", wall)
			part:SetAttribute("Hp", Lane.wallHp(zone, wall))
			local sub = if boss then `BOSS GATE · {info.name}` elseif Lane.isEggWall(wall) then "🥚 Egg wall" else info.name
			addLabel(part, `💪 {Config.format(Lane.wallHp(zone, wall))}`, sub)
		end
	end
	return folder
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function LaneService.Init(self: LaneService)
	self._state = Remotes.createEvent("LaneState")
	local folder = buildLane()
	folder.Parent = workspace
	self._folder = self._maid:Give(folder)
	DataService:OnProfileLoaded(function(player: Player)
		self:_push(player, nil)
	end)
	PetService:OnCoinsChanged(function(player: Player)
		self:_push(player, nil)
	end)
end

function LaneService.Start(self: LaneService)
	self._maid:Give(task.spawn(function()
		while self._folder do
			task.wait(CHECK_INTERVAL)
			for _, player in Players:GetPlayers() do
				self:_check(player)
			end
		end
	end))
end

function LaneService.Destroy(self: LaneService)
	self._folder = nil
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Breaking
--------------------------------------------------------------------------------

function LaneService._check(self: LaneService, player: Player)
	local profile = DataService:GetProfile(player)
	if not profile or profile.zone > Lane.ZONE_COUNT then
		return -- not loaded, or lane complete
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not (root and root:IsA("BasePart") and humanoid and humanoid.Health > 0) then
		return
	end
	local zone, wall = profile.zone, profile.wallsBroken + 1
	if not Lane.inReach(zone, wall, root.Position) then
		return
	end
	-- Check + apply in one non-yielding block (Security-Standards §3.4).
	local hp = Lane.wallHp(zone, wall)
	if Lane.power(profile.clones) < hp then
		return -- the client shows the "need" colour itself from CloneState
	end
	local reward = Lane.coinReward(zone, wall)
	profile.coins += reward
	profile.zone, profile.wallsBroken = Lane.advance(profile.zone, profile.wallsBroken)
	log:Info("break", "Wall broken", nil, { userId = player.UserId, zone = zone, wall = wall, coins = reward })
	self:_push(player, { zone = zone, wall = wall, coins = reward })
	TelemetryService:CoinSource(player, reward, "Gameplay", "Wall")
	TelemetryService:Onboard(player, TelemetryService.STEP.FirstWall)
	if Lane.isEggWall(wall) then
		PetService:GrantFreeEgg(player, zone)
	end
end

function LaneService._push(self: LaneService, player: Player, broke: { zone: number, wall: number, coins: number }?)
	local profile = DataService:GetProfile(player)
	local remote = self._state
	if profile then
		-- Always-current display copy for controllers that connect after the first push.
		player:SetAttribute("Coins", profile.coins)
		player:SetAttribute("Zone", profile.zone)
		player:SetAttribute("WallsBroken", profile.wallsBroken)
	end
	if profile and remote then
		remote:FireClient(player, {
			coins = profile.coins,
			zone = profile.zone,
			wallsBroken = profile.wallsBroken,
			broke = broke,
		})
	end
end

--------------------------------------------------------------------------------
-- Public API (bit 3: eggs spend coins; bit 4: rebirth resets lane)
--------------------------------------------------------------------------------

function LaneService.Refresh(self: LaneService, player: Player)
	self:_push(player, nil)
end

return LaneService.new()
