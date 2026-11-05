--!strict
--[[
	ArmyView (StarterPlayerScripts.Views) - client view class, not a Controller.
	Draws ONE player's clone army: pooled, root-anchored, non-colliding copies of that player's
	avatar, one per merged unit (biggest tiers first), scaled by tier, walking in rows behind them.
	Driven only by the player's replicated attributes "Clones" and "Rebirths" (server display copies),
	so it works for the local player and for everyone else in the server.

	Used by CloneArmyController: the local player gets Config.MAX_RENDERED units and camera fade;
	other players get Config.OTHER_RENDERED units and are hidden beyond a distance.
	Standards: System/Luau-Architecture §1.4, System/Memory-Management (one Maid per view, one per
	character; Destroy cleans both), Engineering-Rules §21 (render caps, no physics).
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local COLUMNS = 5
local SPACING = 4 -- studs at scale 1
local FOLLOW_GAP = 5 -- studs behind the player
local LERP_SPEED = 8
local BOB_HEIGHT = 0.35
local BOB_SPEED = 12
local MOVING_SPEED = 0.5
local FADE_DISTANCE = 7 -- studs per unit of scale: closer to the camera than this -> see-through
local FADE_AMOUNT = 0.75

type Unit = { model: Model, parts: { BasePart }, tier: number, cf: CFrame, faded: boolean }

export type Options = {
	maxUnits: number,
	fadeNearCamera: boolean,
}

type Fields = {
	_maid: Maid.Maid,
	_charMaid: Maid.Maid,
	_player: Player,
	_options: Options,
	_visible: boolean,
	_clones: number,
	_rebirths: number,
	_template: Model?,
	_hipOffset: number, -- template HRP height above its feet at scale 1
	_folder: Folder?,
	_units: { Unit },
	_planDirty: boolean,
}

local ArmyView = {}
ArmyView.__index = ArmyView

export type ArmyView = typeof(setmetatable({} :: Fields, ArmyView))

-- Public interface for owners in other modules (class types do not unify across modules).
export type Handle = {
	Destroy: (self: Handle) -> (),
	SetVisible: (self: Handle, visible: boolean) -> (),
	GetRootPosition: (self: Handle) -> Vector3?,
}

--------------------------------------------------------------------------------
-- Helpers
--------------------------------------------------------------------------------

-- Only the root is anchored: body parts (Motor6D) and accessory handles (welds) follow it. Anchoring
-- every part freezes accessories wherever they were before their welds snapped them into place.
local function stripForDisplay(model: Model)
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then
			d.Anchored = d.Name == "HumanoidRootPart"
			d.CanCollide = false
			d.CanQuery = false
			d.CanTouch = false
			d.CastShadow = false
			d.Massless = true
		elseif d:IsA("LuaSourceContainer") or d:IsA("Sound") then
			d:Destroy()
		end
	end
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
		humanoid.PlatformStand = true
		humanoid.EvaluateStateMachine = false -- no physics state processing on display rigs
	end
end

local function partsOf(model: Model): { BasePart }
	local parts: { BasePart } = {}
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then
			table.insert(parts, d)
		end
	end
	return parts
end

--------------------------------------------------------------------------------
-- Construction
--------------------------------------------------------------------------------

function ArmyView.new(player: Player, options: Options): Handle
	local self: Fields = {
		_maid = Maid.new(),
		_charMaid = Maid.new(),
		_player = player,
		_options = options,
		_visible = true,
		_clones = 0,
		_rebirths = 0,
		_template = nil,
		_hipOffset = 3,
		_folder = nil,
		_units = {},
		_planDirty = true,
	}
	local view = setmetatable(self, ArmyView)

	local function readClones()
		local clones = player:GetAttribute("Clones")
		local whole = if typeof(clones) == "number" then math.floor(clones) else 0
		if whole ~= view._clones then
			view._clones = whole
			view._planDirty = true
		end
	end
	local function readRebirths()
		local rebirths = player:GetAttribute("Rebirths")
		local r = if typeof(rebirths) == "number" then rebirths else 0
		if r ~= view._rebirths then
			view._rebirths = r
			view:_applySkin()
		end
	end
	view._maid:Give(player:GetAttributeChangedSignal("Clones"):Connect(readClones))
	view._maid:Give(player:GetAttributeChangedSignal("Rebirths"):Connect(readRebirths))
	readClones()
	readRebirths()

	view._maid:Give(player.CharacterAdded:Connect(function(character: Model)
		view:_onCharacter(character)
	end))
	view._maid:Give(player.CharacterRemoving:Connect(function()
		view._charMaid:Clean()
	end))
	view._maid:Give(function()
		view._charMaid:Clean()
	end)
	local current = player.Character
	if current then
		task.spawn(view._onCharacter, view, current)
	end
	return (view :: any) :: Handle
end

function ArmyView.Destroy(self: ArmyView)
	self._maid:Clean()
end

-- Hidden views keep listening but render nothing (units released; rebuilt when shown again).
function ArmyView.SetVisible(self: ArmyView, visible: boolean)
	if visible == self._visible then
		return
	end
	self._visible = visible
	if not visible then
		for _, unit in self._units do
			unit.model:Destroy()
		end
		table.clear(self._units)
	end
	self._planDirty = true
end

function ArmyView.GetRootPosition(self: ArmyView): Vector3?
	local character = self._player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root.Position else nil
end

--------------------------------------------------------------------------------
-- Template + pool
--------------------------------------------------------------------------------

function ArmyView._onCharacter(self: ArmyView, character: Model)
	self._charMaid:Clean()
	self._units = {}
	self._planDirty = true

	local humanoid = character:WaitForChild("Humanoid", 10)
	if not (humanoid and humanoid:IsA("Humanoid")) then
		return
	end
	local ok, desc = pcall(function()
		return humanoid:GetAppliedDescription()
	end)
	if not ok or self._player.Character ~= character then
		return
	end
	local built, template = pcall(Players.CreateHumanoidModelFromDescription, Players, desc, Enum.HumanoidRigType.R15)
	if not built or self._player.Character ~= character then
		return
	end
	template.Name = "CloneTemplate"
	stripForDisplay(template)
	local root = template:FindFirstChild("HumanoidRootPart")
	if root and root:IsA("BasePart") then
		template.PrimaryPart = root
		local bbCf, bbSize = template:GetBoundingBox()
		self._hipOffset = root.Position.Y - (bbCf.Position.Y - bbSize.Y / 2)
	end
	self._template = self._charMaid:Give(template)

	local folder = Instance.new("Folder")
	folder.Name = `CloneArmy_{self._player.UserId}`
	folder.Parent = workspace
	self._folder = self._charMaid:Give(folder)
	self:_applySkin()

	self._charMaid:Give(function()
		self._template = nil
		self._folder = nil
		self._units = {}
	end)

	local t = 0
	self._charMaid:Give(RunService.Heartbeat:Connect(function(dt: number)
		t += dt
		if self._visible then
			self:_step(character, dt, t)
		end
	end))
end

-- Rebirth skin: one Highlight adorning the whole army folder (one instance, not one per clone).
function ArmyView._applySkin(self: ArmyView)
	local folder = self._folder
	if not folder then
		return
	end
	local skin = Config.skinFor(self._rebirths)
	local existing = folder:FindFirstChild("Skin")
	if not skin then
		if existing then
			existing:Destroy()
		end
		return
	end
	local highlight: Highlight = if existing and existing:IsA("Highlight") then existing else Instance.new("Highlight")
	highlight.Name = "Skin"
	highlight.FillColor = skin.color
	highlight.FillTransparency = 0.35
	highlight.OutlineColor = skin.color
	highlight.OutlineTransparency = 0.4
	highlight.DepthMode = Enum.HighlightDepthMode.Occluded
	highlight.Adornee = folder
	highlight.Parent = folder
end

-- Reconciles pooled models with the render plan (only when the clone total changed).
function ArmyView._syncPool(self: ArmyView, origin: CFrame)
	local template, folder = self._template, self._folder
	if not (template and folder) then
		return
	end
	local plan = Config.renderPlan(self._clones, self._options.maxUnits)
	local units = self._units
	for i, tier in plan do
		local unit = units[i]
		if not unit then
			local model = template:Clone()
			model.Name = `Clone{i}`
			model.Parent = folder
			unit = { model = model, parts = partsOf(model), tier = 0, cf = origin, faded = false }
			units[i] = unit
		end
		if unit.tier ~= tier then
			unit.tier = tier
			unit.model:ScaleTo(Config.TIERS[tier].scale)
		end
	end
	for i = #units, #plan + 1, -1 do
		units[i].model:Destroy()
		units[i] = nil
	end
end

--------------------------------------------------------------------------------
-- Formation
--------------------------------------------------------------------------------

function ArmyView._step(self: ArmyView, character: Model, dt: number, t: number)
	local root = character:FindFirstChild("HumanoidRootPart")
	if not (root and root:IsA("BasePart")) then
		return -- streamed out (other players) or respawning
	end
	local rootCf = root.CFrame
	if self._planDirty then
		self._planDirty = false
		self:_syncPool(rootCf)
	end
	local units = self._units
	if #units == 0 then
		return
	end

	local look = Vector3.new(rootCf.LookVector.X, 0, rootCf.LookVector.Z)
	if look.Magnitude < 1e-3 then
		look = Vector3.new(0, 0, -1)
	end
	look = look.Unit
	local right = look:Cross(Vector3.yAxis)
	local groundY = rootCf.Position.Y - self._hipOffset
	local moving = root.AssemblyLinearVelocity.Magnitude > MOVING_SPEED
	local alpha = 1 - math.exp(-LERP_SPEED * dt)
	local fadeOn = self._options.fadeNearCamera
	local camera = workspace.CurrentCamera
	local camPos = if camera then camera.CFrame.Position else rootCf.Position

	-- Rows of COLUMNS behind the player; row depth grows with the biggest unit in the row.
	local back = FOLLOW_GAP
	local i = 1
	while i <= #units do
		local rowEnd = math.min(i + COLUMNS - 1, #units)
		local rowScale = Config.TIERS[units[i].tier].scale -- plan is biggest-first
		local spacing = SPACING * rowScale
		back += spacing * 0.5
		local n = rowEnd - i + 1
		for k = i, rowEnd do
			local unit = units[k]
			local scale = Config.TIERS[unit.tier].scale
			local col = (k - i) - (n - 1) / 2
			local flat = rootCf.Position - look * back + right * (col * spacing)
			local bob = if moving then math.abs(math.sin(t * BOB_SPEED + k)) * BOB_HEIGHT * scale else 0
			local pos = Vector3.new(flat.X, groundY + self._hipOffset * scale + bob, flat.Z)
			local target = CFrame.lookAlong(pos, look)
			unit.cf = unit.cf:Lerp(target, alpha)
			unit.model:PivotTo(unit.cf)
			if fadeOn then
				-- Big clones between the camera and the player would block the view: fade them.
				local fade = (unit.cf.Position - camPos).Magnitude < FADE_DISTANCE * scale
				if fade ~= unit.faded then
					unit.faded = fade
					local modifier = if fade then FADE_AMOUNT else 0
					for _, part in unit.parts do
						part.LocalTransparencyModifier = modifier
					end
				end
			end
		end
		back += spacing * 0.5
		i = rowEnd + 1
	end
end

return ArmyView
