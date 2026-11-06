--!strict
--[[
	CloneHudController (StarterPlayerScripts.Controllers)
	Clone counter, rate line, CLONE! tap button (also E / ButtonX) and a "MERGED -> <Tier>!" pop
	when the highest tier goes up. Display only: renders the server's CloneState; sends Tap intent.
	Taps: a client copy of the server bucket (CloneConfig.spendTap at TAP_CLIENT_REFILL) gates the
	remote; only predicted-accepted taps fire and show a "+N" pop (N = server TapValue). Counters
	roll up on critically damped springs; the button squashes on an underdamped one (Spring.luau).

	Standards: System/Luau-Architecture (Init builds UI, Start waits for remotes),
	System/Security-Standards (intent only; server payload shape-checked),
	System/Memory-Management (_maid for controller life, _uiMaid for the screen).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local HudLayout = require(ReplicatedStorage:WaitForChild("HudLayout"))
local LaneConfig = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Spring = require(ReplicatedStorage:WaitForChild("Spring"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))
local Sfx = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Sfx"))

local TAP_ACTION = "CloneTap"
local POP_TIME = 1.6

-- Motion tuning (speed = rad/s, damping 1 = no overshoot).
local ROLL_SPEED, ROLL_DAMPING = 12, 1 -- counters: ~0.5 s to land
local PRESS_SPEED, PRESS_DAMPING = 32, 0.35 -- CLONE! squash and bounce
local PRESS_KICK, REJECT_KICK = -6, -2 -- scale velocity on accepted / rejected tap
local MIN_PRESS_SCALE = 0.6

local TAP_POP_COUNT = 8 -- pooled "+N" labels (4 taps/s x 0.75 s life = 3 live, with headroom)
local TAP_POP_TIME = 0.75
local TAP_POP_RISE = 70 -- px
local TAP_POP_SPREAD = 40 -- px either side of the button centre

type Counter = { spring: Spring.Spring, label: TextLabel?, shown: string, synced: boolean }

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
	_tapValue: number, -- last server-derived clones per tap (shown in "+N")
	_tokens: number, -- client copy of the server tap bucket
	_lastTap: number,
	_press: Spring.Spring,
	_pressScale: UIScale?,
	_counters: { [string]: Counter }, -- Clones, Power, Coins
	_tapPops: { TextLabel },
	_tapPopNext: number,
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
		_tapValue = 1,
		_tokens = Config.TAP_MAX_PER_SEC,
		_lastTap = os.clock(),
		_press = Spring.new(1, PRESS_SPEED, PRESS_DAMPING),
		_pressScale = nil,
		_counters = {},
		_tapPops = {},
		_tapPopNext = 1,
	}
	for _, key in HudLayout.TOP_BAR.pills do
		self._counters[key] = { spring = Spring.new(0, ROLL_SPEED, ROLL_DAMPING), label = nil, shown = "", synced = false }
	end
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
	self._maid:Give(RunService.RenderStepped:Connect(function(dt: number)
		self:_step(dt)
	end))
end

-- Per frame: advance the press spring and every counter; only touch text when it changes.
function CloneHudController._step(self: CloneHudController, dt: number)
	local press, scale = self._press, self._pressScale
	if scale and not Spring.settled(press) then
		Spring.step(press, dt)
		scale.Scale = math.max(MIN_PRESS_SCALE, press.position)
	end
	for _, counter in self._counters do
		local s, label = counter.spring, counter.label
		if label and not Spring.settled(s) then
			Spring.step(s, dt)
			if Spring.settled(s) then
				Spring.snap(s, s.target) -- land exactly on the server value
			end
			local text = Config.format(s.position)
			if text ~= counter.shown then
				counter.shown = text
				label.Text = text
			end
		end
	end
end

-- Server value for a counter: first one snaps (no roll-up from 0 on join), later ones roll.
function CloneHudController._setCounter(self: CloneHudController, key: string, value: number)
	local counter = self._counters[key]
	if not counter then
		return
	end
	if counter.synced then
		counter.spring.target = value
	else
		counter.synced = true
		Spring.snap(counter.spring, value)
		counter.shown = Config.format(value)
		if counter.label then
			counter.label.Text = counter.shown
		end
	end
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
	self:_setCounter("Coins", coins)
end

function CloneHudController.Destroy(self: CloneHudController)
	self._uiMaid:Clean()
	self._maid:Clean()
end

-- Predict the server bucket: only taps it will accept are sent and celebrated. The server stays
-- authoritative (it re-checks and derives the gain); this just keeps feedback honest.
function CloneHudController.Tap(self: CloneHudController)
	local tap = self._tap
	if not tap then
		return
	end
	local now = os.clock()
	local accepted, tokens = Config.spendTap(self._tokens, now - self._lastTap, Config.TAP_CLIENT_REFILL)
	self._tokens, self._lastTap = tokens, now
	if not accepted then
		Spring.impulse(self._press, REJECT_KICK) -- small wobble: "too fast"
		return
	end
	tap:FireServer()
	Sfx.play("tap")
	Spring.impulse(self._press, PRESS_KICK)
	self:_popTap()
end

-- "+N" rising from the top of CLONE!, from a fixed pool (no Instance churn at 4 taps/s).
function CloneHudController._popTap(self: CloneHudController)
	local pops = self._tapPops
	if #pops == 0 then
		return
	end
	local label = pops[self._tapPopNext]
	self._tapPopNext = self._tapPopNext % #pops + 1
	local cb = HudLayout.CLONE_BUTTON
	local x = math.random(-TAP_POP_SPREAD, TAP_POP_SPREAD)
	local start = UDim2.new(cb.pos.X.Scale, cb.pos.X.Offset + x, cb.pos.Y.Scale, cb.pos.Y.Offset - cb.sizePx)
	label.Text = `+{Config.format(self._tapValue)}`
	label.Position = start
	label.Rotation = x / 8
	label.TextTransparency = 0
	label.TextStrokeTransparency = 0
	label.Visible = true
	TweenService:Create(label, TweenInfo.new(TAP_POP_TIME, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Position = start - UDim2.fromOffset(0, TAP_POP_RISE),
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	}):Play()
end

function CloneHudController._render(self: CloneHudController, clones: number, rate: number, tapValue: number)
	self._tapValue = tapValue
	self:_setCounter("Clones", clones)
	self:_setCounter("Power", LaneConfig.power(clones))
	local rateLabel = self._rate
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

-- Thick text outline (replaces the 1 px TextStroke).
local function outline(l: TextLabel, px: number)
	l.TextStrokeTransparency = 1
	local s = Instance.new("UIStroke")
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual
	s.Color = HudLayout.COLORS.textStroke
	s.Thickness = px
	s.Parent = l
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

		-- Glossy icon on the left, overhanging the pill edge (simulator style); number to its right.
		local iconPx = HudLayout.PILL_ICON_PX
		local icon = Instance.new("ImageLabel")
		icon.Name = "Icon"
		icon.BackgroundTransparency = 1
		icon.Image = spec.image
		icon.ScaleType = Enum.ScaleType.Fit
		icon.AnchorPoint = Vector2.new(0, 0.5)
		icon.Position = UDim2.new(0, -10, 0.5, 0)
		icon.Size = UDim2.fromOffset(iconPx, iconPx)
		icon.ZIndex = 2
		icon.Parent = pill

		local hasSub = key == "Clones"
		local textLeft = iconPx - 6
		local value = makeLabel(if key == "Clones" then "Count" else key, pill, 34)
		value.AnchorPoint = Vector2.new(0, 0)
		value.Position = UDim2.new(0, textLeft, 0.04, 0)
		value.Size = UDim2.new(1, -textLeft - 14, if hasSub then 0.6 else 0.9, 0)
		value.TextColor3 = spec.color
		value.Text = "0"
		labels[key] = value
		if hasSub then
			local rate = makeLabel("Rate", pill, 16)
			rate.AnchorPoint = Vector2.new(0, 0)
			rate.Position = UDim2.new(0, textLeft, 0.62, 0)
			rate.Size = UDim2.new(1, -textLeft - 14, 0.34, 0)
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
	button.Text = ""
	button.AutoButtonColor = true
	addCorner(button, UDim.new(0.5, 0))
	addStroke(button, C.buttonStroke, cb.strokePx)
	local pressScale = Instance.new("UIScale") -- driven by the press spring in _step
	pressScale.Parent = button
	-- Caption as a child label: the circle's widest row fits ~90% of its width, and a
	-- Contextual UIStroke gives the chunky outline TextStroke (1 px) can't.
	local caption = makeLabel("Caption", button, 40)
	caption.AnchorPoint = Vector2.new(0.5, 0.5)
	caption.Position = UDim2.fromScale(0.5, 0.5)
	caption.Size = UDim2.fromScale(0.9, 0.4)
	caption.Text = "CLONE!"
	outline(caption, 3)
	button.Parent = gui
	self._uiMaid:Give(button.Activated:Connect(function()
		self:Tap()
	end))

	-- "+N" tap pops: fixed pool, recycled round-robin by _popTap.
	local popLayer = Instance.new("Folder")
	popLayer.Name = "PopLayer"
	popLayer.Parent = gui
	local tapPops = {}
	for i = 1, TAP_POP_COUNT do
		local p = makeLabel(`TapPop{i}`, popLayer, 56)
		p.AnchorPoint = Vector2.new(0.5, 1)
		p.Size = UDim2.fromOffset(180, 60)
		p.TextColor3 = C.pop
		outline(p, 3)
		p.Visible = false
		table.insert(tapPops, p)
	end

	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._count, self._rate, self._pop, self._button = labels.Clones, labels.Rate, pop, button
	self._coins, self._power = labels.Coins, labels.Power
	self._pressScale, self._tapPops, self._tapPopNext = pressScale, tapPops, 1
	for key, counter in self._counters do
		local label = labels[key]
		counter.label = label
		counter.shown = Config.format(counter.spring.position)
		label.Text = counter.shown
	end
end

return CloneHudController.new()
