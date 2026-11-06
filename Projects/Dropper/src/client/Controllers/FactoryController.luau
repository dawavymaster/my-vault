--!strict
--[[
	FactoryController (StarterPlayerScripts.Controllers)
	HUD for the Space Mining factory, built in code:
	  FactoryUI (ScreenGui)
	    Research (Frame)        top centre, under the Currency counter: leaderstats["Research Data"]
	    Overclock (Frame)       bottom right (plot owners only)
	      HeatBar > Fill        Heat 0..100 from the "Heat" player attribute
	      Hold (TextButton)     HOLD to overclock (also V key / gamepad R2); shows the overheat countdown

	It only SENDS INTENT: Overclock(true) on press, Overclock(false) on release, and only when the
	held state changes. Heat, the 3x speed and the overheat penalty are all decided by HeatService;
	this script just draws the attributes it replicates (Heat, Overclock, OverheatUntil).
	Release is sent on every way a hold can end: button up, pointer leaving, input ended anywhere,
	window losing focus, so a stuck "held" state cannot happen by accident.

	Standards: System/Security-Standards (intent only), System/Memory-Management (Maid owns the
	ScreenGui, connections and the action binding), System/Tech-Stack §4 (keyboard, touch, gamepad).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local HOLD_ACTION = "DropperOverclock"

local COLORS = {
	panel = Color3.fromRGB(28, 30, 40),
	text = Color3.fromRGB(240, 240, 245),
	research = Color3.fromRGB(90, 220, 255),
	idle = Color3.fromRGB(255, 140, 40),
	active = Color3.fromRGB(255, 70, 50),
	overheated = Color3.fromRGB(90, 92, 105),
	cool = Color3.fromRGB(80, 200, 255),
	hot = Color3.fromRGB(255, 60, 40),
}

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_remote: RemoteEvent?,
	_holding: boolean, -- what we last told the server
	_researchLabel: TextLabel?,
	_overclockFrame: Frame?,
	_fill: Frame?,
	_button: TextButton?,
}

local FactoryController = {}
FactoryController.__index = FactoryController

export type FactoryController = typeof(setmetatable({} :: Fields, FactoryController))

function FactoryController.new(): FactoryController
	local self: Fields = {
		_maid = Maid.new(),
		_player = Players.LocalPlayer,
		_remote = nil,
		_holding = false,
		_researchLabel = nil,
		_overclockFrame = nil,
		_fill = nil,
		_button = nil,
	}
	return setmetatable(self, FactoryController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function FactoryController.Init(self: FactoryController)
	-- V / gamepad R2 hold. Pass so other bindings on those keys still work.
	ContextActionService:BindAction(HOLD_ACTION, function(_: string, inputState: Enum.UserInputState)
		if inputState == Enum.UserInputState.Begin then
			self:_setHolding(true)
		elseif inputState == Enum.UserInputState.End or inputState == Enum.UserInputState.Cancel then
			self:_setHolding(false)
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.V, Enum.KeyCode.ButtonR2)
	self._maid:Give(function()
		ContextActionService:UnbindAction(HOLD_ACTION)
	end)
end

function FactoryController.Start(self: FactoryController)
	self:_buildUi()

	local remote = Remotes.waitFor("Overclock")
	if remote and remote:IsA("RemoteEvent") then
		self._remote = remote
	else
		warn("[FactoryController] Overclock remote not found")
	end

	-- Any release anywhere ends the hold (finger slid off the button, focus lost, ...).
	self._maid:Give(UserInputService.InputEnded:Connect(function(input: InputObject)
		local t = input.UserInputType
		if t == Enum.UserInputType.MouseButton1 or t == Enum.UserInputType.Touch then
			self:_setHolding(false)
		end
	end))
	self._maid:Give(UserInputService.WindowFocusReleased:Connect(function()
		self:_setHolding(false)
	end))

	self._maid:Give(self._player.AttributeChanged:Connect(function(name: string)
		if name == "Heat" or name == "HeatMax" or name == "Overclock" or name == "OverheatUntil" then
			self:_renderHeat()
		end
	end))
	-- The countdown needs a clock; this is a few property writes per frame, only while overheated.
	self._maid:Give(RunService.Heartbeat:Connect(function()
		if self._player:GetAttribute("OverheatUntil") ~= nil then
			self:_renderHeat()
		end
	end))
	self:_renderHeat()

	local leaderstats = self._player:WaitForChild("leaderstats")
	local research = leaderstats:WaitForChild("Research Data") :: NumberValue
	local function renderResearch()
		local label = self._researchLabel
		if label then
			label.Text = `RD {Config.formatNumber(research.Value)}`
		end
	end
	self._maid:Give(research.Changed:Connect(renderResearch))
	renderResearch()
end

function FactoryController.Destroy(self: FactoryController)
	self:_setHolding(false)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Intent
--------------------------------------------------------------------------------

function FactoryController._setHolding(self: FactoryController, holding: boolean)
	if self._holding == holding then
		return -- only send changes: 2 messages per press, far under the server's rate limit
	end
	if holding and self._player:GetAttribute("OverheatUntil") ~= nil then
		return -- the server would ignore it anyway
	end
	self._holding = holding
	local remote = self._remote
	if remote then
		remote:FireServer(holding)
	end
end

--------------------------------------------------------------------------------
-- Rendering (display copies only)
--------------------------------------------------------------------------------

function FactoryController._renderHeat(self: FactoryController)
	local frame, fill, button = self._overclockFrame, self._fill, self._button
	if not (frame and fill and button) then
		return
	end
	local heat = self._player:GetAttribute("Heat")
	frame.Visible = typeof(heat) == "number" -- only plot owners get a Heat attribute
	local maxHeat = self._player:GetAttribute("HeatMax")
	local cap = if typeof(maxHeat) == "number" and maxHeat > 0 then maxHeat else Config.HEAT_MAX
	local h = if typeof(heat) == "number" then math.clamp(heat / cap, 0, 1) else 0
	fill.Size = UDim2.fromScale(h, 1)
	fill.BackgroundColor3 = COLORS.cool:Lerp(COLORS.hot, h)

	local overheatUntil = self._player:GetAttribute("OverheatUntil")
	if typeof(overheatUntil) == "number" then
		self._holding = false -- the server cancelled our hold
		local left = math.max(0, math.ceil(overheatUntil - Workspace:GetServerTimeNow()))
		button.Text = `OVERHEAT {left}s`
		button.BackgroundColor3 = COLORS.overheated
	elseif self._player:GetAttribute("Overclock") == true then
		button.Text = `x{Config.OVERCLOCK_MULTIPLIER} OVERCLOCK`
		button.BackgroundColor3 = COLORS.active
	else
		button.Text = "HOLD: OVERCLOCK (V)"
		button.BackgroundColor3 = COLORS.idle
	end
end

--------------------------------------------------------------------------------
-- UI construction
--------------------------------------------------------------------------------

local function corner(parent: Instance, radius: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

function FactoryController._buildUi(self: FactoryController)
	local playerGui = self._player:WaitForChild("PlayerGui")

	local gui = Instance.new("ScreenGui")
	gui.Name = "FactoryUI"
	gui.ResetOnSpawn = false
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

	-- Research Data counter (under ShopController's Currency counter at y 12..60)
	local research = Instance.new("Frame")
	research.Name = "Research"
	research.AnchorPoint = Vector2.new(0.5, 0)
	research.Position = UDim2.new(0.5, 0, 0, 66)
	research.Size = UDim2.fromOffset(180, 34)
	research.BackgroundColor3 = COLORS.panel
	research.BackgroundTransparency = 0.15
	corner(research, 10)
	local researchLabel = Instance.new("TextLabel")
	researchLabel.Name = "Amount"
	researchLabel.BackgroundTransparency = 1
	researchLabel.Position = UDim2.fromOffset(10, 4)
	researchLabel.Size = UDim2.new(1, -20, 1, -8)
	researchLabel.Font = Enum.Font.FredokaOne
	researchLabel.TextScaled = true
	researchLabel.TextColor3 = COLORS.research
	researchLabel.Text = "RD 0"
	researchLabel.Parent = research
	research.Parent = gui

	-- Overclock widget (bottom right; mirrors the SHOP button bottom left)
	local frame = Instance.new("Frame")
	frame.Name = "Overclock"
	frame.AnchorPoint = Vector2.new(1, 1)
	frame.Position = UDim2.new(1, -16, 1, -16)
	frame.Size = UDim2.fromOffset(170, 80)
	frame.BackgroundTransparency = 1
	frame.Visible = false

	local bar = Instance.new("Frame")
	bar.Name = "HeatBar"
	bar.Size = UDim2.new(1, 0, 0, 14)
	bar.BackgroundColor3 = COLORS.panel
	corner(bar, 7)
	local fill = Instance.new("Frame")
	fill.Name = "Fill"
	fill.Size = UDim2.fromScale(0, 1)
	fill.BackgroundColor3 = COLORS.cool
	fill.BorderSizePixel = 0
	corner(fill, 7)
	fill.Parent = bar
	bar.Parent = frame

	local button = Instance.new("TextButton")
	button.Name = "Hold"
	button.Position = UDim2.fromOffset(0, 22)
	button.Size = UDim2.new(1, 0, 0, 58)
	button.Font = Enum.Font.FredokaOne
	button.TextScaled = true
	button.TextColor3 = COLORS.text
	button.AutoButtonColor = false
	corner(button, 12)
	button.Parent = frame
	self._maid:Give(button.MouseButton1Down:Connect(function()
		self:_setHolding(true)
	end))
	self._maid:Give(button.MouseButton1Up:Connect(function()
		self:_setHolding(false)
	end))
	self._maid:Give(button.MouseLeave:Connect(function()
		self:_setHolding(false)
	end))
	frame.Parent = gui

	gui.Parent = playerGui
	self._maid:Give(gui)
	self._researchLabel = researchLabel
	self._overclockFrame = frame
	self._fill = fill
	self._button = button
end

return FactoryController.new()
