--!strict
--[[
	CloneHudController (StarterPlayerScripts.Controllers)
	Clone counter, rate line, CLONE! tap button (also E / ButtonX) and a "MERGED -> <Tier>!" pop
	when the highest tier goes up. Display only: renders the server's CloneState; sends Tap intent.

	Standards: System/Luau-Architecture (Init builds UI, Start waits for remotes),
	System/Security-Standards (intent only; server payload shape-checked),
	System/Memory-Management (_maid for controller life, _uiMaid for the screen).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local HudLayout = require(ReplicatedStorage:WaitForChild("HudLayout"))
local LaneConfig = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))
local Sfx = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Sfx"))

local TAP_ACTION = "CloneTap"
local POP_TIME = 1.6

type Fields = {
	_maid: Maid.Maid,
	_uiMaid: Maid.Maid,
	_player: Player,
	_tap: RemoteEvent?,
	_count: TextLabel?,
	_rate: TextLabel?,
	_pop: TextLabel?,
	_button: TextButton?,
	_coins: TextLabel?,
	_power: TextLabel?,
	_topTier: number,
}

local CloneHudController = {}
CloneHudController.__index = CloneHudController

export type CloneHudController = typeof(setmetatable({} :: Fields, CloneHudController))

function CloneHudController.new(): CloneHudController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_tap = nil,
		_count = nil,
		_rate = nil,
		_pop = nil,
		_button = nil,
		_coins = nil,
		_power = nil,
		_topTier = -1, -- -1 = no state yet (don't pop on first push)
	}
	return setmetatable(self, CloneHudController)
end

function CloneHudController.Init(self: CloneHudController)
	Sfx.preload()
	self:_buildUi()
	ContextActionService:BindAction(TAP_ACTION, function(_: string, inputState: Enum.UserInputState)
		if inputState == Enum.UserInputState.Begin then
			self:Tap()
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.E, Enum.KeyCode.ButtonX)
	self._maid:Give(function()
		ContextActionService:UnbindAction(TAP_ACTION)
	end)
end

function CloneHudController.Start(self: CloneHudController)
	self._tap = Remotes.waitFor("Tap")
	local state = Remotes.waitFor("CloneState")
	if not state then
		warn("[CloneHudController] CloneState remote not found")
		return
	end
	self._maid:Give(state.OnClientEvent:Connect(function(payload: unknown)
		if typeof(payload) ~= "table" then
			return
		end
		local p = payload :: any
		if typeof(p.clones) ~= "number" or typeof(p.rate) ~= "number" or typeof(p.tapValue) ~= "number" then
			return
		end
		self:_render(p.clones, p.rate, p.tapValue)
	end))

	local lane = Remotes.waitFor("LaneState")
	if lane then
		self._maid:Give(lane.OnClientEvent:Connect(function(payload: unknown)
			if typeof(payload) == "table" and typeof((payload :: any).coins) == "number" then
				self:_renderCoins((payload :: any).coins)
			end
		end))
	end

	-- Initial sync: the first pushes may have fired before these connections existed.
	local player = self._player
	local clones, rate, tapValue = player:GetAttribute("Clones"), player:GetAttribute("Rate"), player:GetAttribute("TapValue")
	if typeof(clones) == "number" and typeof(rate) == "number" and typeof(tapValue) == "number" then
		self:_render(clones, rate, tapValue)
	end
	local coins = player:GetAttribute("Coins")
	if typeof(coins) == "number" then
		self:_renderCoins(coins)
	end
end

function CloneHudController._renderCoins(self: CloneHudController, coins: number)
	local coinsLabel = self._coins
	if coinsLabel then
		coinsLabel.Text = `💰 {Config.format(coins)}`
	end
end

function CloneHudController.Destroy(self: CloneHudController)
	self._uiMaid:Clean()
	self._maid:Clean()
end

function CloneHudController.Tap(self: CloneHudController)
	local tap = self._tap
	if tap then
		tap:FireServer()
		Sfx.play("tap")
	end
	local button = self._button
	if button then
		local px = HudLayout.CLONE_BUTTON.sizePx
		button.Size = UDim2.fromOffset(px * 0.92, px * 0.92)
		TweenService:Create(button, TweenInfo.new(0.12, Enum.EasingStyle.Back), { Size = UDim2.fromOffset(px, px) }):Play()
	end
end

function CloneHudController._render(self: CloneHudController, clones: number, rate: number, tapValue: number)
	local count, rateLabel, power = self._count, self._rate, self._power
	if count then
		count.Text = `👥 {Config.format(clones)}`
	end
	if power then
		power.Text = `⚔ {Config.format(LaneConfig.power(clones))}`
	end
	if rateLabel then
		rateLabel.Text = `+{Config.formatRate(rate)}/s  ·  tap +{Config.format(tapValue)}`
	end
	local top = Config.topTier(clones)
	if self._topTier >= 0 and top > self._topTier and top >= 2 then
		self:_popMerge(Config.TIERS[top].name)
	end
	self._topTier = top
end

function CloneHudController._popMerge(self: CloneHudController, tierName: string)
	local pop = self._pop
	if not pop then
		return
	end
	Sfx.play("merge")
	pop.Text = `MERGED → {tierName}!`
	pop.TextTransparency = 0
	pop.TextStrokeTransparency = 0
	pop.Position = UDim2.fromScale(0.5, 0.3)
	TweenService:Create(pop, TweenInfo.new(POP_TIME, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
		Position = UDim2.fromScale(0.5, 0.22),
	}):Play()
end

local function makeLabel(name: string, parent: Instance, textSize: number): TextLabel
	local l = Instance.new("TextLabel")
	l.Name = name
	l.BackgroundTransparency = 1
	l.Font = HudLayout.FONT
	l.TextColor3 = HudLayout.COLORS.text
	l.TextStrokeColor3 = HudLayout.COLORS.textStroke
	l.TextStrokeTransparency = 0
	l.TextScaled = true
	l.AnchorPoint = Vector2.new(0.5, 0)
	l.Parent = parent
	local c = Instance.new("UITextSizeConstraint")
	c.MaxTextSize = textSize
	c.Parent = l
	return l
end

function CloneHudController._buildUi(self: CloneHudController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end

	local gui = Instance.new("ScreenGui")
	gui.Name = "CloneHud"
	gui.ResetOnSpawn = false
	Responsive.attach(gui, self._uiMaid) -- scales the whole screen down on phones (UiConfig)
	gui.IgnoreGuiInset = false

	local C = HudLayout.COLORS
	local function addCorner(parent: Instance, radius: UDim)
		local corner = Instance.new("UICorner")
		corner.CornerRadius = radius
		corner.Parent = parent
	end
	local function addStroke(parent: Instance, color: Color3, thickness: number)
		local stroke = Instance.new("UIStroke")
		stroke.Thickness = thickness
		stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		stroke.Color = color
		stroke.Parent = parent
	end

	-- Top bar: Power | Clones (+ rate) | Coins pills, centred.
	local tb = HudLayout.TOP_BAR
	local topBar = Instance.new("Frame")
	topBar.Name = "TopBar"
	topBar.BackgroundTransparency = 1
	topBar.AnchorPoint = tb.anchor
	topBar.Position = tb.pos
	topBar.Size = tb.size
	local row = Instance.new("UIListLayout")
	row.FillDirection = Enum.FillDirection.Horizontal
	row.HorizontalAlignment = Enum.HorizontalAlignment.Center
	row.Padding = UDim.new(0, tb.gap)
	row.SortOrder = Enum.SortOrder.LayoutOrder
	row.Parent = topBar
	topBar.Parent = gui

	local pillW = (tb.size.X.Offset - (#tb.pills - 1) * tb.gap) / #tb.pills
	local labels: { [string]: TextLabel } = {}
	for i, key in tb.pills do
		local spec = HudLayout.PILLS[key]
		local pill = Instance.new("Frame")
		pill.Name = `{key}Pill`
		pill.LayoutOrder = i
		pill.Size = UDim2.new(0, pillW, 1, 0)
		pill.BackgroundColor3 = C.panel
		pill.BackgroundTransparency = 0.15
		addCorner(pill, UDim.new(0.5, 0))
		addStroke(pill, spec.color, HudLayout.STROKE_PX)
		pill.Parent = topBar

		local hasSub = key == "Clones"
		local value = makeLabel(if key == "Clones" then "Count" else key, pill, 34)
		value.Position = UDim2.fromScale(0.5, 0.04)
		value.Size = UDim2.fromScale(0.86, if hasSub then 0.6 else 0.9)
		value.TextColor3 = spec.color
		value.Text = `{spec.icon} 0`
		labels[key] = value
		if hasSub then
			local rate = makeLabel("Rate", pill, 16)
			rate.Position = UDim2.fromScale(0.5, 0.62)
			rate.Size = UDim2.fromScale(0.86, 0.34)
			rate.TextColor3 = C.rate
			rate.Text = ""
			labels.Rate = rate
		end
	end

	local pop = makeLabel("MergePop", gui, 64)
	pop.AnchorPoint = Vector2.new(0.5, 0.5)
	pop.Size = UDim2.fromScale(0.6, 0.1)
	pop.TextColor3 = C.pop
	pop.TextTransparency = 1
	pop.TextStrokeTransparency = 1

	-- CLONE! button: bottom-centre, below the army's safe zone.
	local cb = HudLayout.CLONE_BUTTON
	local button = Instance.new("TextButton")
	button.Name = "CloneButton"
	button.AnchorPoint = cb.anchor
	button.Position = cb.pos
	button.Size = UDim2.fromOffset(cb.sizePx, cb.sizePx)
	button.BackgroundColor3 = C.button
	button.Font = HudLayout.FONT
	button.TextColor3 = C.text
	button.TextStrokeColor3 = C.textStroke
	button.TextStrokeTransparency = 0
	button.TextScaled = true
	button.Text = "CLONE!"
	button.AutoButtonColor = true
	addCorner(button, UDim.new(0.5, 0))
	addStroke(button, C.buttonStroke, cb.strokePx)
	local pad = Instance.new("UIPadding")
	pad.PaddingLeft = UDim.new(0.15, 0)
	pad.PaddingRight = UDim.new(0.15, 0)
	pad.Parent = button
	button.Parent = gui
	self._uiMaid:Give(button.Activated:Connect(function()
		self:Tap()
	end))

	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._count, self._rate, self._pop, self._button = labels.Clones, labels.Rate, pop, button
	self._coins, self._power = labels.Coins, labels.Power
end

return CloneHudController.new()
