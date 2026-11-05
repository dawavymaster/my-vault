--!strict
--[[
	ShopController (StarterPlayerScripts.Controllers)
	🛒 SHOP button -> panel of gamepasses (owned ✓ from "Pass_<key>" attributes) and developer
	products. Buying opens the Roblox purchase prompt (MarketplaceService); the server grants on
	its own callbacks. Items whose dashboard ID is still 0 use the Studio-only DevGrant remote in
	Studio, and show "Coming soon" on live servers.

	Standards: System/Luau-Architecture, System/Security-Standards (the client never grants or
	prices anything), System/Memory-Management (_uiMaid screen, attribute connections in _maid).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Shop = require(ReplicatedStorage:WaitForChild("ShopConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))

local BUY_COLOR = Color3.fromRGB(70, 180, 90)
local OWNED_COLOR = Color3.fromRGB(80, 80, 95)
local DEV_GRANT_TIMEOUT = 2 -- seconds to look for the Studio-only remote

type Fields = {
	_maid: Maid.Maid,
	_uiMaid: Maid.Maid,
	_player: Player,
	_dev: RemoteFunction?,
	_panel: Frame?,
	_passButtons: { [string]: TextButton },
	_toast: TextLabel?,
}

local ShopController = {}
ShopController.__index = ShopController

export type ShopController = typeof(setmetatable({} :: Fields, ShopController))

function ShopController.new(): ShopController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_dev = nil,
		_panel = nil,
		_passButtons = {},
		_toast = nil,
	}
	return setmetatable(self, ShopController)
end

function ShopController.Init(self: ShopController)
	self:_buildUi()
end

function ShopController.Start(self: ShopController)
	for _, key in Shop.PASS_ORDER do
		self._maid:Give(self._player:GetAttributeChangedSignal(`Pass_{key}`):Connect(function()
			self:_renderPasses()
		end))
	end
	self:_renderPasses()
	-- Studio-only remote; absent on live servers (short wait, then give up).
	local folder = ReplicatedStorage:WaitForChild("CloneNet", 10)
	local dev = folder and folder:WaitForChild("DevGrant", DEV_GRANT_TIMEOUT)
	if dev and dev:IsA("RemoteFunction") then
		self._dev = dev
	end
end

function ShopController.Destroy(self: ShopController)
	self._uiMaid:Clean()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Buying (prompt only; the server grants)
--------------------------------------------------------------------------------

function ShopController._buy(self: ShopController, key: string, isPass: boolean)
	local item = if isPass then Shop.PASSES[key] else Shop.PRODUCTS[key]
	if not item then
		return
	end
	if isPass and self._player:GetAttribute(`Pass_{key}`) == true then
		return
	end
	if item.id ~= 0 then
		if isPass then
			MarketplaceService:PromptGamePassPurchase(self._player, item.id)
		else
			MarketplaceService:PromptProductPurchase(self._player, item.id)
		end
		return
	end
	local dev = self._dev
	if not dev then
		self:_showToast("Coming soon!")
		return
	end
	task.spawn(function()
		local ok, success, message = pcall(dev.InvokeServer, dev, key)
		if ok and typeof(message) == "string" then
			self:_showToast(message)
		elseif not ok or success ~= true then
			self:_showToast("Purchase failed")
		end
	end)
end

--------------------------------------------------------------------------------
-- UI
--------------------------------------------------------------------------------

local function textButton(name: string, parent: Instance, text: string, color: Color3): TextButton
	local b = Instance.new("TextButton")
	b.Name = name
	b.BackgroundColor3 = color
	b.Font = Enum.Font.FredokaOne
	b.TextScaled = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.TextStrokeTransparency = 0
	b.Text = text
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 8)
	c.Parent = b
	b.Parent = parent
	return b
end

local function textLabel(name: string, parent: Instance, text: string, size: UDim2, pos: UDim2): TextLabel
	local l = Instance.new("TextLabel")
	l.Name = name
	l.BackgroundTransparency = 1
	l.Font = Enum.Font.FredokaOne
	l.TextScaled = true
	l.TextColor3 = Color3.new(1, 1, 1)
	l.TextStrokeTransparency = 0
	l.TextXAlignment = Enum.TextXAlignment.Left
	l.Text = text
	l.Size = size
	l.Position = pos
	l.Parent = parent
	return l
end

function ShopController._row(self: ShopController, parent: Instance, order: number, key: string, item: Shop.Item, isPass: boolean)
	local row = Instance.new("Frame")
	row.Name = key
	row.LayoutOrder = order
	row.Size = UDim2.new(1, -12, 0, 56)
	row.BackgroundColor3 = Color3.fromRGB(45, 45, 62)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 10)
	c.Parent = row
	textLabel("Name", row, item.name, UDim2.new(0.62, 0, 0.5, -2), UDim2.fromOffset(12, 4))
	local desc = textLabel("Desc", row, item.description, UDim2.new(0.62, 0, 0.4, 0), UDim2.new(0, 12, 0.55, 0))
	desc.TextColor3 = Color3.fromRGB(200, 200, 210)
	local buy = textButton("Buy", row, `R$ {item.robux}`, BUY_COLOR)
	buy.AnchorPoint = Vector2.new(1, 0.5)
	buy.Position = UDim2.new(1, -10, 0.5, 0)
	buy.Size = UDim2.new(0.3, 0, 0, 40)
	self._uiMaid:Give(buy.Activated:Connect(function()
		self:_buy(key, isPass)
	end))
	if isPass then
		self._passButtons[key] = buy
	end
	row.Parent = parent
end

function ShopController._buildUi(self: ShopController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "ShopUI"
	gui.ResetOnSpawn = false
	Responsive.attach(gui, self._uiMaid) -- scales the whole screen down on phones (UiConfig)
	gui.DisplayOrder = 6

	local open = textButton("ShopButton", gui, "🛒 SHOP", Color3.fromRGB(250, 190, 40))
	open.AnchorPoint = Vector2.new(1, 1)
	open.Position = UDim2.new(1, -24, 1, -190)
	open.Size = UDim2.fromOffset(150, 52)

	local panel = Instance.new("Frame")
	panel.Name = "Panel"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromOffset(560, 460) -- fits the 560-tall responsive canvas (UiConfig); list scrolls
	panel.BackgroundColor3 = Color3.fromRGB(30, 30, 45)
	panel.Visible = false
	local pc = Instance.new("UICorner")
	pc.CornerRadius = UDim.new(0, 16)
	pc.Parent = panel
	panel.Parent = gui
	self._uiMaid:Give(open.Activated:Connect(function()
		panel.Visible = not panel.Visible
	end))

	textLabel("Header", panel, "🛒 Shop", UDim2.new(1, -80, 0, 36), UDim2.fromOffset(16, 10))
	local close = textButton("Close", panel, "X", Color3.fromRGB(200, 60, 60))
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -10, 0, 10)
	close.Size = UDim2.fromOffset(36, 36)
	self._uiMaid:Give(close.Activated:Connect(function()
		panel.Visible = false
	end))

	local list = Instance.new("ScrollingFrame")
	list.Name = "List"
	list.Position = UDim2.fromOffset(12, 56)
	list.Size = UDim2.new(1, -24, 1, -68)
	list.BackgroundTransparency = 1
	list.ScrollBarThickness = 8
	list.AutomaticCanvasSize = Enum.AutomaticSize.Y
	list.CanvasSize = UDim2.new()
	list.Parent = panel
	local layout = Instance.new("UIListLayout")
	layout.Padding = UDim.new(0, 6)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = list

	local order = 0
	local function section(title: string)
		order += 1
		local l = textLabel(`Section{order}`, list, title, UDim2.new(1, -12, 0, 28), UDim2.new())
		l.LayoutOrder = order
		l.TextColor3 = Color3.fromRGB(255, 215, 60)
	end
	section("Gamepasses (forever)")
	for _, key in Shop.PASS_ORDER do
		order += 1
		self:_row(list, order, key, Shop.PASSES[key], true)
	end
	section("Items")
	for _, key in Shop.PRODUCT_ORDER do
		order += 1
		self:_row(list, order, key, Shop.PRODUCTS[key], false)
	end

	local toast = textLabel("Toast", gui, "", UDim2.fromScale(0.6, 0.06), UDim2.fromScale(0.2, 0.1))
	toast.TextXAlignment = Enum.TextXAlignment.Center
	toast.TextColor3 = Color3.fromRGB(255, 215, 60)
	toast.TextTransparency = 1
	toast.TextStrokeTransparency = 1
	toast.ZIndex = 5

	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._panel, self._toast = panel, toast
end

function ShopController._renderPasses(self: ShopController)
	for key, b in self._passButtons do
		local owned = self._player:GetAttribute(`Pass_{key}`) == true
		b.Text = if owned then "Owned ✓" else `R$ {Shop.PASSES[key].robux}`
		b.BackgroundColor3 = if owned then OWNED_COLOR else BUY_COLOR
		b.AutoButtonColor = not owned
	end
end

function ShopController._showToast(self: ShopController, message: string)
	local toast = self._toast
	if not toast then
		return
	end
	toast.Text = message
	toast.TextTransparency = 0
	toast.TextStrokeTransparency = 0
	TweenService:Create(toast, TweenInfo.new(0.6, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, 2), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	}):Play()
end

return ShopController.new()
