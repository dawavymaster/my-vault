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
		button.Size = UDim2.fromScale(0.15, 0.15)
		TweenService:Create(button, TweenInfo.new(0.12, Enum.EasingStyle.Back), { Size = UDim2.fromScale(0.16, 0.16) }):Play()
	end
end

function CloneHudController._render(self: CloneHudController, clones: number, rate: number, tapValue: number)
	local count, rateLabel = self._count, self._rate
	if count then
		count.Text = `{Config.format(clones)} Clones`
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
	l.Font = Enum.Font.FredokaOne
	l.TextColor3 = Color3.new(1, 1, 1)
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

	local count = makeLabel("Count", gui, 56)
	count.Position = UDim2.new(0.5, 0, 0, 8)
	count.Size = UDim2.new(0.5, 0, 0, 56)
	count.Text = "0 Clones"

	local rate = makeLabel("Rate", gui, 24)
	rate.Position = UDim2.new(0.5, 0, 0, 64)
	rate.Size = UDim2.new(0.5, 0, 0, 26)
	rate.TextColor3 = Color3.fromRGB(150, 255, 170)
	rate.Text = ""

	local coins = makeLabel("Coins", gui, 30)
	coins.AnchorPoint = Vector2.new(0, 0.5)
	coins.Position = UDim2.new(0, 16, 0.5, 0)
	coins.Size = UDim2.new(0.25, 0, 0, 34)
	coins.TextXAlignment = Enum.TextXAlignment.Left
	coins.TextColor3 = Color3.fromRGB(255, 215, 60)
	coins.Text = "💰 0"

	local pop = makeLabel("MergePop", gui, 64)
	pop.AnchorPoint = Vector2.new(0.5, 0.5)
	pop.Size = UDim2.fromScale(0.6, 0.1)
	pop.TextColor3 = Color3.fromRGB(255, 220, 80)
	pop.TextTransparency = 1
	pop.TextStrokeTransparency = 1

	local button = Instance.new("TextButton")
	button.Name = "CloneButton"
	button.AnchorPoint = Vector2.new(1, 1)
	button.Position = UDim2.new(1, -24, 1, -24)
	button.Size = UDim2.fromScale(0.16, 0.16)
	button.BackgroundColor3 = Color3.fromRGB(80, 170, 255)
	button.Font = Enum.Font.FredokaOne
	button.TextColor3 = Color3.new(1, 1, 1)
	button.TextStrokeTransparency = 0
	button.TextScaled = true
	button.Text = "CLONE!"
	button.AutoButtonColor = true
	local aspect = Instance.new("UIAspectRatioConstraint")
	aspect.AspectRatio = 1
	aspect.Parent = button
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.5, 0)
	corner.Parent = button
	local stroke = Instance.new("UIStroke")
	stroke.Thickness = 4
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	stroke.Color = Color3.fromRGB(20, 60, 120)
	stroke.Parent = button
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
	self._count, self._rate, self._pop, self._button, self._coins = count, rate, pop, button, coins
end

return CloneHudController.new()
