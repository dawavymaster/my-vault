--!strict
--[[
	LaneController (StarterPlayerScripts.Controllers)
	Local view of the shared lane: hides walls this player has broken (and turns their collision
	off locally so the character walks through), tints the next wall's label green/red by Army
	Power, and plays a shatter + "+N coins" pop when the server reports a break.

	Display only. Server payloads (LaneState, CloneState) are shape-checked; nothing is sent back.
	Standards: System/Luau-Architecture, System/Security-Standards, System/Memory-Management
	(connections in _maid; debris parts destroyed by task.delay).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Map = require(ReplicatedStorage:WaitForChild("MapConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Sfx = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Sfx"))

local LANE_TIMEOUT = 10
local DEBRIS_COUNT = 14
local DEBRIS_LIFETIME = 2
local CAN_COLOR = Color3.fromRGB(120, 255, 120)
local NEED_COLOR = Color3.fromRGB(255, 110, 110)

type Fields = {
	_maid: Maid.Maid,
	_walls: { [string]: BasePart }, -- "zone:wall" -> part
	_zone: number,
	_broken: number,
	_power: number,
}

local LaneController = {}
LaneController.__index = LaneController

export type LaneController = typeof(setmetatable({} :: Fields, LaneController))

function LaneController.new(): LaneController
	local self: Fields = { _maid = Maid.new(), _walls = {}, _zone = 1, _broken = 0, _power = 0 }
	return setmetatable(self, LaneController)
end

local function key(zone: number, wall: number): string
	return `{zone}:{wall}`
end

function LaneController.Init(_self: LaneController) end

function LaneController.Start(self: LaneController)
	local folder = workspace:WaitForChild("Lane", LANE_TIMEOUT)
	if not folder then
		warn("[LaneController] Lane not found")
		return
	end
	-- StreamingEnabled: walls stream in and out, so register them as they arrive and apply the
	-- current state to each one (a re-streamed part comes back with server collision/visibility).
	local function track(d: Instance)
		if not d:IsA("BasePart") then
			return
		end
		local zone, wall = d:GetAttribute("Zone"), d:GetAttribute("Wall")
		if typeof(zone) == "number" and typeof(wall) == "number" then
			self._walls[key(zone, wall)] = d
			self:_renderWall(zone, wall, d)
			if zone == self._zone and wall == self._broken + 1 then
				self:_renderNext()
			end
		end
	end
	self._maid:Give(folder.DescendantAdded:Connect(track))
	self._maid:Give(folder.DescendantRemoving:Connect(function(d: Instance)
		local zone, wall = d:GetAttribute("Zone"), d:GetAttribute("Wall")
		if typeof(zone) == "number" and typeof(wall) == "number" and self._walls[key(zone, wall)] == d then
			self._walls[key(zone, wall)] = nil
		end
	end))
	for _, d in folder:GetDescendants() do
		track(d)
	end

	local laneState = Remotes.waitFor("LaneState")
	if laneState then
		self._maid:Give(laneState.OnClientEvent:Connect(function(payload: unknown)
			if typeof(payload) ~= "table" then
				return
			end
			local p = payload :: any
			if typeof(p.zone) ~= "number" or typeof(p.wallsBroken) ~= "number" then
				return
			end
			local broke = p.broke
			if typeof(broke) == "table" and typeof(broke.zone) == "number" and typeof(broke.wall) == "number" then
				self:_shatter(broke.zone, broke.wall, if typeof(broke.coins) == "number" then broke.coins else 0)
			end
			self._zone, self._broken = p.zone, p.wallsBroken
			self:_render()
		end))
	end

	local cloneState = Remotes.waitFor("CloneState")
	if cloneState then
		self._maid:Give(cloneState.OnClientEvent:Connect(function(payload: unknown)
			if typeof(payload) == "table" and typeof((payload :: any).clones) == "number" then
				local power = Lane.power((payload :: any).clones)
				if power ~= self._power then
					self._power = power
					self:_renderNext()
				end
			end
		end))
	end

	-- Initial sync from the server's attributes (first pushes may predate these connections).
	local player = Players.LocalPlayer
	local zone, broken, clones = player:GetAttribute("Zone"), player:GetAttribute("WallsBroken"), player:GetAttribute("Clones")
	if typeof(zone) == "number" and typeof(broken) == "number" then
		self._zone, self._broken = zone, broken
	end
	if typeof(clones) == "number" then
		self._power = Lane.power(clones)
	end
	self:_render()
end

function LaneController.Destroy(self: LaneController)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Rendering
--------------------------------------------------------------------------------

local function setLabelVisible(part: BasePart, visible: boolean)
	local gui = part:FindFirstChild("Label")
	if gui and gui:IsA("SurfaceGui") then
		gui.Enabled = visible
	end
end

function LaneController._renderWall(self: LaneController, zone: number, wall: number, part: BasePart)
	local broken = Lane.isBroken(zone, wall, self._zone, self._broken)
	part.LocalTransparencyModifier = if broken then 1 else 0
	part.CanCollide = not broken -- local only: lets this player's (client-owned) character through
	setLabelVisible(part, not broken)
end

function LaneController._render(self: LaneController)
	for k, part in self._walls do
		local zone, wall = string.match(k, "^(%d+):(%d+)$")
		self:_renderWall(tonumber(zone) :: number, tonumber(wall) :: number, part)
	end
	self:_renderNext()
end

-- Colours the next wall's HP label by whether current power can break it.
function LaneController._renderNext(self: LaneController)
	local part = self._walls[key(self._zone, self._broken + 1)]
	if not part then
		return
	end
	local gui = part:FindFirstChild("Label")
	local hpLabel = gui and gui:FindFirstChild("Hp")
	if hpLabel and hpLabel:IsA("TextLabel") then
		local hp = Lane.wallHp(self._zone, self._broken + 1)
		local can = self._power >= hp
		hpLabel.TextColor3 = if can then CAN_COLOR else NEED_COLOR
		hpLabel.Text = if can then `💪 {Config.format(hp)} ✓` else `💪 {Config.format(hp)}`
	end
end

function LaneController._shatter(self: LaneController, zone: number, wall: number, coins: number)
	local part = self._walls[key(zone, wall)]
	if not part then
		return
	end
	local origin = part.Position
	Sfx.play("smash")
	Sfx.play("coin")
	for _ = 1, DEBRIS_COUNT do
		local chunk = Instance.new("Part")
		chunk.Size = Vector3.new(math.random(2, 5), math.random(2, 5), math.random(1, 3))
		chunk.Color = part.Color
		chunk.Material = part.Material
		chunk.CanQuery = false
		chunk.CanTouch = false
		-- Lands on the lane floor but never blocks characters (MapService registers the groups).
		chunk.CollisionGroup = Map.DEBRIS_GROUP
		chunk.CFrame = CFrame.new(origin + Vector3.new(math.random(-15, 15), math.random(-6, 8), 0))
		chunk.AssemblyLinearVelocity = Vector3.new(math.random(-30, 30), math.random(20, 50), math.random(-40, -10))
		chunk.AssemblyAngularVelocity = Vector3.new(math.random(-8, 8), math.random(-8, 8), math.random(-8, 8))
		chunk.Parent = workspace
		task.delay(DEBRIS_LIFETIME, function()
			chunk:Destroy()
		end)
	end

	-- "+N coins" billboard rising from the wall.
	local anchor = Instance.new("Part")
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.CanTouch = false
	anchor.Transparency = 1
	anchor.Size = Vector3.one
	anchor.Position = origin + Vector3.new(0, 4, 6)
	local bb = Instance.new("BillboardGui")
	bb.Size = UDim2.fromOffset(260, 70)
	bb.AlwaysOnTop = true
	bb.Parent = anchor
	local text = Instance.new("TextLabel")
	text.BackgroundTransparency = 1
	text.Size = UDim2.fromScale(1, 1)
	text.Font = Enum.Font.FredokaOne
	text.TextScaled = true
	text.TextColor3 = Color3.fromRGB(255, 215, 60)
	text.TextStrokeTransparency = 0
	text.Text = if Lane.isBoss(wall) then `BOSS DOWN! +{Config.format(coins)} 💰` else `+{Config.format(coins)} 💰`
	text.Parent = bb
	anchor.Parent = workspace
	TweenService:Create(anchor, TweenInfo.new(1.5), { Position = anchor.Position + Vector3.new(0, 10, 0) }):Play()
	TweenService:Create(text, TweenInfo.new(1.5, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
	task.delay(1.6, function()
		anchor:Destroy()
	end)
end

return LaneController.new()
