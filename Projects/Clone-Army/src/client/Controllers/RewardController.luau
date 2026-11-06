--!strict
--[[
	RewardController (StarterPlayerScripts.Controllers)
	🎁 REWARDS button (with a "!" badge when the daily reward is ready) -> panel with the 7-day
	streak row + CLAIM, and a code box + REDEEM. Opens itself once per session when a daily
	reward is waiting. Reads DailyReady / DailyDay attributes; sends only intent.

	Standards: System/Luau-Architecture, System/Security-Standards (intent only; the typed code is
	sent to the server and never shown to other players, so no text filtering is needed),
	System/Memory-Management (_uiMaid screen, attribute connections in _maid).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local R = require(ReplicatedStorage:WaitForChild("RetentionConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))
local Sfx = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Sfx"))

local GOLD = Color3.fromRGB(255, 215, 60)
local DIM = Color3.fromRGB(60, 60, 78)
local READY = Color3.fromRGB(70, 190, 100)

type Fields = {
	_maid: Maid.Maid,
	_uiMaid: Maid.Maid,
	_player: Player,
	_claimFn: RemoteFunction?,
	_redeemFn: RemoteFunction?,
	_busy: boolean,
	_autoOpened: boolean,
	_panel: Frame?,
	_badge: TextLabel?,
	_days: { Frame },
	_claim: TextButton?,
	_codeBox: TextBox?,
	_message: TextLabel?,
}

local RewardController = {}
RewardController.__index = RewardController

export type RewardController = typeof(setmetatable({} :: Fields, RewardController))

function RewardController.new(): RewardController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_claimFn = nil,
		_redeemFn = nil,
		_busy = false,
		_autoOpened = false,
		_panel = nil,
		_badge = nil,
		_days = {},
		_claim = nil,
		_codeBox = nil,
		_message = nil,
	}
	return setmetatable(self, RewardController)
end

function RewardController.Init(self: RewardController)
	self:_buildUi()
end

function RewardController.Start(self: RewardController)
	self._claimFn = Remotes.waitForFunction("ClaimDaily")
	self._redeemFn = Remotes.waitForFunction("RedeemCode")
	for _, name in { "DailyReady", "DailyDay" } do
		self._maid:Give(self._player:GetAttributeChangedSignal(name):Connect(function()
			self:_render()
		end))
	end
	self:_render()
end

function RewardController.Destroy(self: RewardController)
	self._uiMaid:Clean()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- State
--------------------------------------------------------------------------------

function RewardController._render(self: RewardController)
	local ready = self._player:GetAttribute("DailyReady") == true
	local dayAttr = self._player:GetAttribute("DailyDay")
	local day = if typeof(dayAttr) == "number" then dayAttr else 1
	local badge, claim, panel = self._badge, self._claim, self._panel
	if badge then
		badge.Visible = ready
	end
	if claim then
		claim.Text = if ready then `CLAIM DAY {day}` else "Come back tomorrow"
		claim.BackgroundColor3 = if ready then READY else DIM
		claim.AutoButtonColor = ready
	end
	for i, box in self._days do
		local stroke = box:FindFirstChildOfClass("UIStroke")
		local isToday = i == day
		box.BackgroundColor3 = if i < day or (isToday and not ready) then Color3.fromRGB(45, 90, 60) else DIM
		if stroke then
			stroke.Color = if isToday then GOLD else Color3.fromRGB(90, 90, 110)
			stroke.Thickness = if isToday then 3 else 1
		end
	end
	-- Open once per session when a reward is waiting.
	-- DailyReady is only set after the profile loads, so it alone gates the auto-open (waiting on Zone
	-- too raced: if Zone arrived second the panel never opened).
	if ready and panel and not self._autoOpened then
		self._autoOpened = true
		panel.Visible = true
	end
end

function RewardController._invoke(self: RewardController, fn: RemoteFunction?, ...: any)
	if not fn or self._busy then
		return
	end
	self._busy = true
	local args = table.pack(...)
	task.spawn(function()
		local ok, success, message = pcall(fn.InvokeServer, fn, table.unpack(args, 1, args.n))
		self._busy = false
		if not ok then
			self:_say("Something went wrong, try again", false)
			return
		end
		if typeof(message) == "string" then
			self:_say(message, success == true)
		end
		if success == true then
			Sfx.play("coin")
			local box = self._codeBox
			if box then
				box.Text = ""
			end
		end
	end)
end

function RewardController._say(self: RewardController, text: string, good: boolean)
	local message = self._message
	if not message then
		return
	end
	message.Text = text
	message.TextColor3 = if good then Color3.fromRGB(150, 255, 170) else Color3.fromRGB(255, 130, 130)
	message.TextTransparency = 0
	TweenService:Create(message, TweenInfo.new(0.6, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, 4), { TextTransparency = 1 }):Play()
end

--------------------------------------------------------------------------------
-- UI
--------------------------------------------------------------------------------

local function corner(parent: Instance, r: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r)
	c.Parent = parent
end

local function text(class: "TextLabel" | "TextButton", name: string, parent: Instance, value: string, color: Color3?): any
	local t = Instance.new(class) :: any
	t.Name = name
	t.BackgroundTransparency = if class == "TextLabel" then 1 else 0
	t.BackgroundColor3 = color or DIM
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.TextColor3 = Color3.new(1, 1, 1)
	t.TextStrokeTransparency = 0.2
	t.Text = value
	t.Parent = parent
	if class == "TextButton" then
		corner(t, 10)
	end
	return t
end

function RewardController._buildUi(self: RewardController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "RewardUI"
	gui.ResetOnSpawn = false
	Responsive.attach(gui, self._uiMaid) -- scales the whole screen down on phones (UiConfig)
	gui.DisplayOrder = 6

	local open: TextButton = text("TextButton", "RewardsButton", gui, "🎁 REWARDS", Color3.fromRGB(170, 90, 230))
	open.AnchorPoint = Vector2.new(1, 1)
	open.Position = UDim2.new(1, -24, 1, -252)
	open.Size = UDim2.fromOffset(150, 52)
	local badge: TextLabel = text("TextLabel", "Badge", open, "!", Color3.fromRGB(230, 50, 50))
	badge.BackgroundTransparency = 0
	badge.AnchorPoint = Vector2.new(0.5, 0.5)
	badge.Position = UDim2.fromScale(1, 0)
	badge.Size = UDim2.fromOffset(26, 26)
	badge.Visible = false
	corner(badge, 13)

	local panel = Instance.new("Frame")
	panel.Name = "Panel"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromOffset(560, 360)
	panel.BackgroundColor3 = Color3.fromRGB(30, 30, 45)
	panel.Visible = false
	corner(panel, 16)
	panel.Parent = gui
	self._uiMaid:Give(open.Activated:Connect(function()
		panel.Visible = not panel.Visible
	end))

	local title: TextLabel = text("TextLabel", "Title", panel, "🎁 Daily Streak", GOLD)
	title.Position = UDim2.fromOffset(16, 10)
	title.Size = UDim2.new(1, -80, 0, 34)
	title.TextXAlignment = Enum.TextXAlignment.Left
	local close: TextButton = text("TextButton", "Close", panel, "X", Color3.fromRGB(200, 60, 60))
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -10, 0, 10)
	close.Size = UDim2.fromOffset(36, 36)
	self._uiMaid:Give(close.Activated:Connect(function()
		panel.Visible = false
	end))

	for i = 1, R.CYCLE do
		local box = Instance.new("Frame")
		box.Name = `Day{i}`
		box.Position = UDim2.fromOffset(16 + (i - 1) * 76, 54)
		box.Size = UDim2.fromOffset(70, 86)
		box.BackgroundColor3 = DIM
		corner(box, 10)
		local stroke = Instance.new("UIStroke")
		stroke.Parent = box
		local d: TextLabel = text("TextLabel", "Day", box, `Day {i}`)
		d.Position = UDim2.fromOffset(4, 4)
		d.Size = UDim2.new(1, -8, 0, 22)
		local reward: TextLabel = text("TextLabel", "Reward", box, `💰×{R.DAILY_EGGS[i]}` .. (if R.dailyEgg(i) then "\n🥚" else ""))
		reward.Position = UDim2.fromOffset(4, 30)
		reward.Size = UDim2.new(1, -8, 0, 50)
		box.Parent = panel
		table.insert(self._days, box)
	end
	local hint: TextLabel = text("TextLabel", "Hint", panel, "💰×N = coins worth N eggs in your zone · miss a day and the streak restarts")
	hint.Position = UDim2.fromOffset(16, 146)
	hint.Size = UDim2.new(1, -32, 0, 20)
	hint.TextColor3 = Color3.fromRGB(190, 190, 205)

	local claim: TextButton = text("TextButton", "Claim", panel, "CLAIM", READY)
	claim.AnchorPoint = Vector2.new(0.5, 0)
	claim.Position = UDim2.new(0.5, 0, 0, 174)
	claim.Size = UDim2.fromOffset(260, 46)
	self._uiMaid:Give(claim.Activated:Connect(function()
		if self._player:GetAttribute("DailyReady") == true then
			self:_invoke(self._claimFn)
		end
	end))

	local codeTitle: TextLabel = text("TextLabel", "CodeTitle", panel, "🎟 Codes", GOLD)
	codeTitle.Position = UDim2.fromOffset(16, 232)
	codeTitle.Size = UDim2.fromOffset(120, 30)
	codeTitle.TextXAlignment = Enum.TextXAlignment.Left
	local box = Instance.new("TextBox")
	box.Name = "CodeBox"
	box.Position = UDim2.fromOffset(16, 266)
	box.Size = UDim2.new(1, -170, 0, 42)
	box.BackgroundColor3 = Color3.fromRGB(20, 20, 30)
	box.Font = Enum.Font.FredokaOne
	box.TextScaled = true
	box.TextColor3 = Color3.new(1, 1, 1)
	box.PlaceholderText = "Enter code"
	box.Text = ""
	box.ClearTextOnFocus = false
	corner(box, 10)
	box.Parent = panel
	local redeem: TextButton = text("TextButton", "Redeem", panel, "REDEEM", Color3.fromRGB(80, 140, 230))
	redeem.AnchorPoint = Vector2.new(1, 0)
	redeem.Position = UDim2.new(1, -16, 0, 266)
	redeem.Size = UDim2.fromOffset(140, 42)
	self._uiMaid:Give(redeem.Activated:Connect(function()
		self:_invoke(self._redeemFn, box.Text)
	end))
	self._uiMaid:Give(box.FocusLost:Connect(function(enterPressed: boolean)
		if enterPressed then
			self:_invoke(self._redeemFn, box.Text)
		end
	end))

	local message: TextLabel = text("TextLabel", "Message", panel, "")
	message.Position = UDim2.fromOffset(16, 316)
	message.Size = UDim2.new(1, -32, 0, 30)
	message.TextTransparency = 1

	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._panel, self._badge, self._claim, self._codeBox, self._message = panel, badge, claim, box, message
end

return RewardController.new()
