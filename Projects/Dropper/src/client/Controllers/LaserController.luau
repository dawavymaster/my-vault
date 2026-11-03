--!strict
--[[
	LaserController (StarterPlayerScripts.Controllers)
	Client side of the Overcharge Mining Laser (the Tool itself is granted by LaserService on spawn).

	While the tool is equipped AND activated (left mouse / tap held, gamepad R2 held via Tool.Activated):
	  - every frame (RenderStepped): raycast from the camera through the pointer (screen centre on
	    gamepad), move the beam's end Attachment to the hit point; if the hit part has a DropID
	    attribute (a belt ore drawn by BallController) it becomes the target
	  - 5 Hz (Heartbeat accumulator, LASER_TICK): HeatOre:FireServer(dropId) if, and only if, the beam
	    touched an ore during that 0.2 s window (the last one touched is sent; ores are small and move). The accumulator is clamped to one tick, so a frame hitch never bursts messages.
	The client sends nothing but the dropId; the server checks type, rate, tool, range and ownership.

	Beam: a Beam between the tool's Barrel Attachment and an Attachment in Terrain (created on equip,
	destroyed on unequip). It is local only: other players do not see your beam (they do see
	overcharged ores glow, see OreOvercharged). Everything per-equip lives in one Maid that is cleaned
	on Unequipped / tool removal, so no connection outlives the equip.

	Standards: System/Security-Standards (intent only), System/Memory-Management (Maid per equip;
	no per-frame table allocation: the RaycastParams and filter list are reused),
	System/Tech-Stack §4 (mouse, touch, gamepad).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local MAX_DISTANCE = 300 -- raycast length from the camera
local BEAM_IDLE = Color3.fromRGB(255, 120, 40)
local BEAM_LOCKED = Color3.fromRGB(255, 230, 90)

type Fields = {
	_maid: Maid.Maid,
	_equipMaid: Maid.Maid?,
	_player: Player,
	_remote: RemoteEvent?,
	_params: RaycastParams,
	_filter: { Instance },
	_active: boolean,
	_target: string?, -- DropID under the pointer this frame (beam colour)
	_pending: string?, -- last DropID touched since the previous send (sent at the next 5 Hz tick)
	_accumulator: number,
}

local LaserController = {}
LaserController.__index = LaserController

export type LaserController = typeof(setmetatable({} :: Fields, LaserController))

function LaserController.new(): LaserController
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	local self: Fields = {
		_maid = Maid.new(),
		_equipMaid = nil,
		_player = Players.LocalPlayer,
		_remote = nil,
		_params = params,
		_filter = {},
		_active = false,
		_target = nil,
		_pending = nil,
		_accumulator = 0,
	}
	return setmetatable(self, LaserController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function LaserController.Init(_self: LaserController) end

function LaserController.Start(self: LaserController)
	local remote = Remotes.waitFor("HeatOre")
	if remote and remote:IsA("RemoteEvent") then
		self._remote = remote
	else
		warn("[LaserController] HeatOre remote not found")
	end

	-- The tool moves Backpack -> Character when equipped; watch the character for it.
	local function onCharacter(character: Model)
		self._maid:Give(character.ChildAdded:Connect(function(child: Instance)
			if child:IsA("Tool") and child.Name == Config.LASER_TOOL_NAME then
				self:_onEquipped(child, character)
			end
		end))
		local current = character:FindFirstChild(Config.LASER_TOOL_NAME)
		if current and current:IsA("Tool") then
			self:_onEquipped(current, character)
		end
	end
	self._maid:Give(self._player.CharacterAdded:Connect(onCharacter))
	if self._player.Character then
		onCharacter(self._player.Character)
	end
end

function LaserController.Destroy(self: LaserController)
	self:_onUnequipped()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Equip / unequip
--------------------------------------------------------------------------------

function LaserController._onEquipped(self: LaserController, tool: Tool, character: Model)
	self:_onUnequipped() -- never two equips at once
	local handle = tool:FindFirstChild("Handle")
	local barrel = handle and handle:FindFirstChild("Barrel")
	if not (barrel and barrel:IsA("Attachment")) then
		return
	end

	local maid = Maid.new()
	self._equipMaid = maid
	self._active = false
	self._target = nil
	self._accumulator = 0

	-- Raycast ignores our own character (and the tool in it).
	table.clear(self._filter)
	table.insert(self._filter, character)
	self._params.FilterDescendantsInstances = self._filter

	local endPoint = Instance.new("Attachment")
	endPoint.Name = "LaserEnd"
	endPoint.Parent = Workspace.Terrain
	maid:Give(endPoint)

	local beam = Instance.new("Beam")
	beam.Name = "LaserBeam"
	beam.Attachment0 = barrel
	beam.Attachment1 = endPoint
	beam.Width0 = 0.25
	beam.Width1 = 0.12
	beam.FaceCamera = true
	beam.LightEmission = 1
	beam.Color = ColorSequence.new(BEAM_IDLE)
	beam.Enabled = false
	beam.Parent = barrel
	maid:Give(beam)

	maid:Give(tool.Activated:Connect(function()
		self._active = true
		self._accumulator = Config.LASER_TICK -- first hit goes out on the next Heartbeat
		beam.Enabled = true
	end))
	maid:Give(tool.Deactivated:Connect(function()
		self._active = false
		self._target = nil
		self._pending = nil
		beam.Enabled = false
	end))
	maid:Give(tool.Unequipped:Connect(function()
		self:_onUnequipped()
	end))
	maid:Give(tool.AncestryChanged:Connect(function()
		if tool.Parent ~= character then
			self:_onUnequipped() -- dropped / destroyed / died
		end
	end))

	-- Every frame: aim + beam end + current target.
	maid:Give(RunService.RenderStepped:Connect(function()
		if self._active then
			self:_aim(endPoint, beam)
		end
	end))

	-- 5 Hz send, accumulator on Heartbeat (no while-wait loop).
	maid:Give(RunService.Heartbeat:Connect(function(dt: number)
		if not self._active then
			return
		end
		self._accumulator = math.min(self._accumulator + dt, Config.LASER_TICK) -- clamp: no bursts after hitches
		if self._accumulator < Config.LASER_TICK then
			return
		end
		self._accumulator = 0
		-- Ores are small and moving, so the pointer is on one only some frames. Send the last ore the
		-- beam touched during this tick window (if any), not just whatever is under it at the tick.
		local target = self._pending
		self._pending = nil
		local remote = self._remote
		if target and remote then
			remote:FireServer(target) -- only when a valid target was hit this window
		end
	end))
end

function LaserController._onUnequipped(self: LaserController)
	local maid = self._equipMaid
	self._equipMaid = nil
	self._active = false
	self._target = nil
	if maid then
		maid:Clean() -- disconnects everything from this equip and destroys the beam + end attachment
	end
end

--------------------------------------------------------------------------------
-- Aiming
--------------------------------------------------------------------------------

function LaserController._aim(self: LaserController, endPoint: Attachment, beam: Beam)
	local camera = Workspace.CurrentCamera
	if not camera then
		return
	end
	local screen = if UserInputService:GetLastInputType() == Enum.UserInputType.Gamepad1
		then camera.ViewportSize / 2 -- gamepad: aim at screen centre
		else UserInputService:GetMouseLocation()
	local ray = camera:ViewportPointToRay(screen.X, screen.Y)
	local result = Workspace:Raycast(ray.Origin, ray.Direction * MAX_DISTANCE, self._params)

	local target: string? = nil
	if result then
		endPoint.WorldPosition = result.Position
		local id = result.Instance:GetAttribute("DropID")
		if typeof(id) == "string" then
			target = id
		end
	else
		endPoint.WorldPosition = ray.Origin + ray.Direction * MAX_DISTANCE
	end
	if target then
		self._pending = target
	end
	if target ~= self._target then
		beam.Color = ColorSequence.new(if target then BEAM_LOCKED else BEAM_IDLE)
	end
	self._target = target
end

return LaserController.new()
