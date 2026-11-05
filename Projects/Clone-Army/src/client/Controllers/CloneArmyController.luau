--!strict
--[[
	CloneArmyController (StarterPlayerScripts.Controllers)
	Draws the local player's army: at most CloneConfig.MAX_RENDERED pooled, anchored, non-colliding
	copies of the player's avatar, one per merged unit (biggest tiers first), scaled by tier and
	walking in a formation behind the player.

	Visual only: the clone total comes from the server's CloneState (display copy).
	Standards: System/Luau-Architecture, System/Memory-Management (character Maid owns the template,
	pool and Heartbeat; cleaned on CharacterRemoving), Engineering-Rules §21 (render cap, no physics).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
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

type Fields = {
	_maid: Maid.Maid,
	_charMaid: Maid.Maid,
	_player: Player,
	_clones: number,
	_template: Model?,
	_hipOffset: number, -- template HRP height above its feet at scale 1
	_folder: Folder?,
	_units: { Unit },
	_planDirty: boolean,
	_rebirths: number,
}

local CloneArmyController = {}
CloneArmyController.__index = CloneArmyController

export type CloneArmyController = typeof(setmetatable({} :: Fields, CloneArmyController))

function CloneArmyController.new(): CloneArmyController
	local self: Fields = {
		_maid = Maid.new(),
		_charMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_clones = 0,
		_template = nil,
		_hipOffset = 3,
		_folder = nil,
		_units = {},
		_planDirty = true,
		_rebirths = 0,
	}
	return setmetatable(self, CloneArmyController)
end

function CloneArmyController.Init(_self: CloneArmyController) end

function CloneArmyController.Start(self: CloneArmyController)
	local state = Remotes.waitFor("CloneState")
	if state then
		self._maid:Give(state.OnClientEvent:Connect(function(payload: unknown)
			if typeof(payload) == "table" and typeof((payload :: any).clones) == "number" then
				local whole = math.floor((payload :: any).clones)
				if whole ~= math.floor(self._clones) then
					self._planDirty = true
				end
				self._clones = whole
				local rebirths = (payload :: any).rebirths
				if typeof(rebirths) == "number" and rebirths ~= self._rebirths then
					self._rebirths = rebirths
					self:_applySkin()
				end
			end
		end))
	end

	-- Initial sync from the server's attributes (first pushes may predate this connection).
	local clones, rebirths = self._player:GetAttribute("Clones"), self._player:GetAttribute("Rebirths")
	if typeof(clones) == "number" then
		self._clones = math.floor(clones)
		self._planDirty = true
	end
	if typeof(rebirths) == "number" then
		self._rebirths = rebirths
	end

	self._maid:Give(self._player.CharacterAdded:Connect(function(character: Model)
		self:_onCharacter(character)
	end))
	self._maid:Give(self._player.CharacterRemoving:Connect(function()
		self._charMaid:Clean()
	end))
	local current = self._player.Character
	if current then
		task.spawn(self._onCharacter, self, current)
	end
	self._maid:Give(function()
		self._charMaid:Clean()
	end)
end

function CloneArmyController.Destroy(self: CloneArmyController)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Template + pool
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

function CloneArmyController._onCharacter(self: CloneArmyController, character: Model)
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
		self:_step(character, dt, t)
	end))
end

-- Rebirth skin: one Highlight adorning the whole army folder (one instance, not one per clone).
function CloneArmyController._applySkin(self: CloneArmyController)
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
function CloneArmyController._syncPool(self: CloneArmyController, origin: CFrame)
	local template, folder = self._template, self._folder
	if not (template and folder) then
		return
	end
	local plan = Config.renderPlan(self._clones, Config.MAX_RENDERED)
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

function CloneArmyController._step(self: CloneArmyController, character: Model, dt: number, t: number)
	local root = character:FindFirstChild("HumanoidRootPart")
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not (root and root:IsA("BasePart") and humanoid) then
		return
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
		back += spacing * 0.5
		i = rowEnd + 1
	end
end

return CloneArmyController.new()
