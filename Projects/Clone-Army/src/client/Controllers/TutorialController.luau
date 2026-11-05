--!strict
--[[
	TutorialController (StarterPlayerScripts.Controllers)
	Onboarding: a banner with the current step (TutorialConfig.currentStep), a pulsing outline on
	the button to press, and a glowing beam from the player to the in-world target (a lane wall).
	Progress is derived from replicated player attributes + "pets panel opened", so returning
	players skip finished steps and nothing is saved. A Skip button hides it for the session.

	Display only. Looks up other controllers' UI by name in PlayerGui (CloneHud, PetsUI,
	RebirthUI) and never changes their state.
	Standards: System/Luau-Architecture, System/Memory-Management (_uiMaid screen, _stepMaid per
	step: pulse tween, beam, attachments and retry thread), Engineering-Rules §21.
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Tutorial = require(ReplicatedStorage:WaitForChild("TutorialConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))

local WATCHED = { "Clones", "Zone", "WallsBroken", "Rebirths", "PetRarities" }
local PULSE_COLOR = Color3.fromRGB(255, 230, 80)
local BEAM_COLOR = Color3.fromRGB(255, 220, 60)
local TARGET_RETRY = 1 -- seconds between looks for a streamed-out wall / missing button

type Fields = {
	_maid: Maid.Maid,
	_uiMaid: Maid.Maid,
	_stepMaid: Maid.Maid,
	_player: Player,
	_step: number, -- -1 = not rendered yet
	_openedPets: boolean,
	_skipped: boolean,
	_banner: Frame?,
	_text: TextLabel?,
	_count: TextLabel?,
}

local TutorialController = {}
TutorialController.__index = TutorialController

export type TutorialController = typeof(setmetatable({} :: Fields, TutorialController))

function TutorialController.new(): TutorialController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_stepMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_step = -1,
		_openedPets = false,
		_skipped = false,
		_banner = nil,
		_text = nil,
		_count = nil,
	}
	return setmetatable(self, TutorialController)
end

function TutorialController.Init(self: TutorialController)
	self:_buildUi()
end

function TutorialController.Start(self: TutorialController)
	for _, name in WATCHED do
		self._maid:Give(self._player:GetAttributeChangedSignal(name):Connect(function()
			self:_update()
		end))
	end
	self._maid:Give(self._player.CharacterAdded:Connect(function()
		self._step = -1 -- rebuild the beam on the new character
		self:_update()
	end))
	self._maid:Give(function()
		self._stepMaid:Clean()
	end)
	-- "Opened the pets panel" is the one client-side signal.
	local playerGui = self._player:WaitForChild("PlayerGui")
	local petsUi = playerGui:WaitForChild("PetsUI", 10)
	local panel = petsUi and petsUi:WaitForChild("Panel", 5)
	if panel and panel:IsA("GuiObject") then
		self._maid:Give(panel:GetPropertyChangedSignal("Visible"):Connect(function()
			if panel.Visible and not self._openedPets then
				self._openedPets = true
				self:_update()
			end
		end))
	end
	self:_update()
end

function TutorialController.Destroy(self: TutorialController)
	self._uiMaid:Clean()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- State
--------------------------------------------------------------------------------

local function num(player: Player, name: string, default: number): number
	local v = player:GetAttribute(name)
	return if typeof(v) == "number" then v else default
end

function TutorialController._state(self: TutorialController): Tutorial.State
	local p = self._player
	local rarities = p:GetAttribute("PetRarities")
	local pets = 0
	if typeof(rarities) == "string" then
		for _ in string.gmatch(rarities, "[^,]+") do
			pets += 1
		end
	end
	return {
		clones = num(p, "Clones", 0),
		zone = num(p, "Zone", 1),
		wallsBroken = num(p, "WallsBroken", 0),
		rebirths = num(p, "Rebirths", 0),
		pets = pets,
		openedPets = self._openedPets,
	}
end

function TutorialController._update(self: TutorialController)
	if self._player:GetAttribute("Zone") == nil then
		return -- profile not loaded yet: don't flash step 1 at a returning player
	end
	local step = if self._skipped then 0 else Tutorial.currentStep(self:_state())
	if step == self._step then
		return
	end
	local wasActive = self._step > 0
	self._step = step
	self._stepMaid:Clean()
	local banner, text, count = self._banner, self._text, self._count
	if not (banner and text and count) then
		return
	end
	if step == 0 then
		if wasActive and not self._skipped then
			text.Text = "🎉 Tutorial complete! Keep cloning."
			count.Text = ""
			banner.Visible = true
			self._stepMaid:Give(task.delay(4, function()
				banner.Visible = false
			end))
		else
			banner.Visible = false
		end
		return
	end
	local info = Tutorial.STEPS[step]
	text.Text = info.text
	count.Text = `{step}/{Tutorial.STEP_COUNT}`
	banner.Visible = true
	-- Targets may not exist yet (streamed-out wall, UI still building): retry until found.
	self._stepMaid:Give(task.spawn(function()
		local pulsed, beamed = info.ui == nil, info.wall == nil
		while not (pulsed and beamed) do
			if not pulsed then
				pulsed = self:_pulse(info.ui :: string)
			end
			if not beamed then
				beamed = self:_beam(info.wall :: number)
			end
			if not (pulsed and beamed) then
				task.wait(TARGET_RETRY)
			end
		end
	end))
end

--------------------------------------------------------------------------------
-- Pointers
--------------------------------------------------------------------------------

-- Pulsing outline on "Gui.Button" in PlayerGui. True once applied.
function TutorialController._pulse(self: TutorialController, path: string): boolean
	local guiName, buttonName = string.match(path, "^([^.]+)%.([^.]+)$")
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	local gui = playerGui and guiName and playerGui:FindFirstChild(guiName)
	local button = gui and buttonName and gui:FindFirstChild(buttonName, true)
	if not (button and button:IsA("GuiObject")) then
		return false
	end
	local stroke = Instance.new("UIStroke")
	stroke.Name = "TutorialPulse"
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	stroke.Color = PULSE_COLOR
	stroke.Thickness = 2
	stroke.Parent = button
	self._stepMaid:Give(stroke)
	local tween = TweenService:Create(stroke, TweenInfo.new(0.6, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true), { Thickness = 7 })
	tween:Play()
	self._stepMaid:Give(function()
		tween:Cancel()
	end)
	return true
end

-- Glowing beam from the character to zone 1 wall `wall`. True once applied.
function TutorialController._beam(self: TutorialController, wall: number): boolean
	local character = self._player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local lane = workspace:FindFirstChild("Lane")
	local zone1 = lane and lane:FindFirstChild("Zone1")
	local target = zone1 and zone1:FindFirstChild(`Wall{wall}`)
	if not (root and root:IsA("BasePart") and target and target:IsA("BasePart")) then
		return false
	end
	local a0 = Instance.new("Attachment")
	a0.Name = "TutorialFrom"
	a0.Parent = root
	local a1 = Instance.new("Attachment")
	a1.Name = "TutorialTo"
	a1.Position = Vector3.new(0, 0, target.Size.Z / 2 + 1) -- just in front of the wall's +Z face
	a1.Parent = target
	local beam = Instance.new("Beam")
	beam.Name = "TutorialBeam"
	beam.Attachment0, beam.Attachment1 = a0, a1
	beam.Color = ColorSequence.new(BEAM_COLOR)
	beam.Transparency = NumberSequence.new(0.2, 0.6)
	beam.Width0, beam.Width1 = 0.6, 2
	beam.LightEmission = 1
	beam.FaceCamera = true
	beam.Segments = 1
	beam.Parent = root
	self._stepMaid:Give(beam)
	self._stepMaid:Give(a0)
	self._stepMaid:Give(a1)
	return true
end

--------------------------------------------------------------------------------
-- UI
--------------------------------------------------------------------------------

function TutorialController._buildUi(self: TutorialController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "TutorialUI"
	gui.ResetOnSpawn = false
	Responsive.attach(gui, self._uiMaid) -- scales the whole screen down on phones (UiConfig)
	gui.DisplayOrder = 3

	local banner = Instance.new("Frame")
	banner.Name = "Banner"
	banner.AnchorPoint = Vector2.new(0.5, 0)
	banner.Position = UDim2.new(0.5, 0, 0, 100)
	banner.Size = UDim2.new(0.55, 0, 0, 52)
	banner.BackgroundColor3 = Color3.fromRGB(25, 25, 40)
	banner.BackgroundTransparency = 0.15
	banner.Visible = false
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 12)
	corner.Parent = banner
	local stroke = Instance.new("UIStroke")
	stroke.Color = PULSE_COLOR
	stroke.Thickness = 2
	stroke.Parent = banner
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(640, 52)
	limit.Parent = banner

	local count = Instance.new("TextLabel")
	count.Name = "Count"
	count.BackgroundTransparency = 1
	count.Position = UDim2.fromOffset(10, 8)
	count.Size = UDim2.fromOffset(44, 36)
	count.Font = Enum.Font.FredokaOne
	count.TextScaled = true
	count.TextColor3 = PULSE_COLOR
	count.Text = ""
	count.Parent = banner

	local text = Instance.new("TextLabel")
	text.Name = "Text"
	text.BackgroundTransparency = 1
	text.Position = UDim2.fromOffset(60, 6)
	text.Size = UDim2.new(1, -140, 1, -12)
	text.Font = Enum.Font.FredokaOne
	text.TextScaled = true
	text.TextColor3 = Color3.new(1, 1, 1)
	text.TextXAlignment = Enum.TextXAlignment.Left
	text.Text = ""
	text.Parent = banner

	local skip = Instance.new("TextButton")
	skip.Name = "Skip"
	skip.AnchorPoint = Vector2.new(1, 0.5)
	skip.Position = UDim2.new(1, -8, 0.5, 0)
	skip.Size = UDim2.fromOffset(64, 30)
	skip.BackgroundColor3 = Color3.fromRGB(70, 70, 90)
	skip.Font = Enum.Font.FredokaOne
	skip.TextScaled = true
	skip.TextColor3 = Color3.new(1, 1, 1)
	skip.Text = "Skip"
	local sc = Instance.new("UICorner")
	sc.CornerRadius = UDim.new(0, 8)
	sc.Parent = skip
	skip.Parent = banner
	self._uiMaid:Give(skip.Activated:Connect(function()
		self._skipped = true
		self:_update()
	end))

	banner.Parent = gui
	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._banner, self._text, self._count = banner, text, count
end

return TutorialController.new()
