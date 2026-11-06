--!strict
--[[
	ShopController (StarterPlayerScripts.Controllers)
	Builds the on-screen UI in code (StarterGui stays empty):
	  DropperUI (ScreenGui)
	    Currency (Frame)      top centre: live Currency counter
	    ShopButton (TextButton) bottom left: opens the shop (also B key / gamepad Y)
	    Shop (Frame)          the upgrade list: one row per upgrade
	      Row_<Id>: name + level, description, effect "now -> next", Buy button with cost
	    Toast (TextLabel)     purchase result / visitor notice

	It only SENDS INTENT (BuyUpgrade with an upgrade id). Levels, cost checks and currency all
	live on the server; the client re-renders from leaderstats + player attributes it publishes.

	Standards: System/Security-Standards (intent only; server reply shape-checked),
	System/Memory-Management (Maid for connections and the ScreenGui),
	System/Tech-Stack §4 (keyboard, touch and gamepad input).
	References: SmashBrain "Buy upgrades" (Adventure Game Series, server-validated shop).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local TOGGLE_ACTION = "ToggleDropperShop"
local TOAST_TIME = 2

local COLORS = {
	panel = Color3.fromRGB(28, 30, 40),
	row = Color3.fromRGB(42, 45, 60),
	text = Color3.fromRGB(240, 240, 245),
	muted = Color3.fromRGB(160, 165, 185),
	accent = Color3.fromRGB(255, 205, 60),
	buy = Color3.fromRGB(70, 190, 100),
	cannot = Color3.fromRGB(90, 92, 105),
	locked = Color3.fromRGB(120, 70, 70),
}

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Row = { level: TextLabel, effect: TextLabel, buy: TextButton }

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_buyRemote: RemoteFunction?,
	_gui: ScreenGui?,
	_shop: Frame?,
	_currencyLabel: TextLabel?,
	_currencyScale: UIScale?,
	_toast: TextLabel?,
	_rows: { [Config.UpgradeId]: Row },
	_pending: boolean, -- a purchase is in flight
	_toastToken: number,
}

local ShopController = {}
ShopController.__index = ShopController

export type ShopController = typeof(setmetatable({} :: Fields, ShopController))

function ShopController.new(): ShopController
	local self: Fields = {
		_maid = Maid.new(),
		_player = Players.LocalPlayer,
		_buyRemote = nil,
		_gui = nil,
		_shop = nil,
		_currencyLabel = nil,
		_currencyScale = nil,
		_toast = nil,
		_rows = {},
		_pending = false,
		_toastToken = 0,
	}
	return setmetatable(self, ShopController)
end

--------------------------------------------------------------------------------
-- Small UI helpers
--------------------------------------------------------------------------------

local function corner(parent: Instance, radius: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

local function label(parent: Instance, name: string, text: string, size: UDim2, pos: UDim2, color: Color3): TextLabel
	local l = Instance.new("TextLabel")
	l.Name = name
	l.BackgroundTransparency = 1
	l.Size = size
	l.Position = pos
	l.Font = Enum.Font.GothamMedium
	l.Text = text
	l.TextColor3 = color
	l.TextScaled = true
	l.TextXAlignment = Enum.TextXAlignment.Left
	l.Parent = parent
	return l
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function ShopController.Init(self: ShopController)
	-- Keyboard B, gamepad Y; touch players use the on-screen SHOP button.
	ContextActionService:BindAction(TOGGLE_ACTION, function(_: string, inputState: Enum.UserInputState)
		if inputState == Enum.UserInputState.Begin then
			self:_toggle()
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.B, Enum.KeyCode.ButtonY)
	self._maid:Give(function()
		ContextActionService:UnbindAction(TOGGLE_ACTION)
	end)
end

function ShopController.Start(self: ShopController)
	self:_buildUi() -- here, not Init: waiting for PlayerGui may yield

	local remote = Remotes.waitFor("BuyUpgrade")
	if remote and remote:IsA("RemoteFunction") then
		self._buyRemote = remote
	else
		warn("[ShopController] BuyUpgrade remote not found")
	end

	-- Re-render whenever the server publishes new levels or lifetime earnings.
	self._maid:Give(self._player.AttributeChanged:Connect(function(name: string)
		if name == "TotalEarned" or string.sub(name, 1, 4) == "Upg_" then
			self:_render()
		elseif name == "DropperStatus" and self._player:GetAttribute("DropperStatus") == "NoPlot" then
			self:_showToast("All plots are taken: you are visiting. Your progress is safe.")
		end
	end))

	-- leaderstats is created by the server once data loads.
	local leaderstats = self._player:WaitForChild("leaderstats")
	local research = leaderstats:WaitForChild("Research Data") :: NumberValue
	self._maid:Give(research.Changed:Connect(function()
		self:_render() -- research rows turn green when affordable
	end))
	local currency = leaderstats:WaitForChild("Currency") :: NumberValue
	local last = currency.Value
	self._maid:Give(currency.Changed:Connect(function()
		if currency.Value > last then
			self:_bump() -- tiny pop when money comes in
		end
		last = currency.Value
		self:_render()
	end))
	self:_render()
end

function ShopController.Destroy(self: ShopController)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- State read (display copies only)
--------------------------------------------------------------------------------

function ShopController._readState(self: ShopController): (number, Config.Levels, number, number)
	local leaderstats = self._player:FindFirstChild("leaderstats")
	local currencyValue = leaderstats and leaderstats:FindFirstChild("Currency")
	local currency = if currencyValue and currencyValue:IsA("NumberValue") then currencyValue.Value else 0
	local researchValue = leaderstats and leaderstats:FindFirstChild("Research Data")
	local research = if researchValue and researchValue:IsA("NumberValue") then researchValue.Value else 0

	local levels = Config.newLevels()
	for _, id in Config.order() do
		local v = self._player:GetAttribute(`Upg_{id}`)
		levels[id] = if typeof(v) == "number" then v else 0
	end
	local total = self._player:GetAttribute("TotalEarned")
	return currency, levels, if typeof(total) == "number" then total else 0, research
end

--------------------------------------------------------------------------------
-- Rendering
--------------------------------------------------------------------------------

function ShopController._render(self: ShopController)
	local currency, levels, totalEarned, research = self:_readState()
	if self._currencyLabel then
		self._currencyLabel.Text = `$ {Config.formatNumber(currency)}`
	end

	for id, row in self._rows do
		local def = Config.getUpgrade(id)
		local level = levels[id]
		row.level.Text = `{def.name}  Lv {level}/{def.maxLevel}`
		row.effect.Text = Config.effectText(id, levels)

		local cost = Config.costFor(id, level)
		if not Config.isUnlocked(id, levels, totalEarned) then
			row.buy.Text = "LOCKED"
			row.buy.BackgroundColor3 = COLORS.locked
			row.effect.Text = Config.unlockText(id)
		elseif cost == nil then
			row.buy.Text = "MAX"
			row.buy.BackgroundColor3 = COLORS.cannot
		else
			local paysResearch = Config.costCurrency(id) == "Research"
			local wallet = if paysResearch then research else currency
			row.buy.Text = if paysResearch then `RD {Config.formatNumber(cost)}` else `$ {Config.formatNumber(cost)}`
			row.buy.BackgroundColor3 = if wallet >= cost then COLORS.buy else COLORS.cannot
		end
	end
end

function ShopController._bump(self: ShopController)
	local scale = self._currencyScale
	if scale then
		scale.Scale = 1.12
		TweenService:Create(scale, TweenInfo.new(0.15), { Scale = 1 }):Play()
	end
end

function ShopController._toggle(self: ShopController)
	local shop = self._shop
	if shop then
		shop.Visible = not shop.Visible
		if shop.Visible then
			self:_render()
		end
	end
end

function ShopController._showToast(self: ShopController, text: string)
	local toast = self._toast
	if not toast then
		return
	end
	self._toastToken += 1
	local token = self._toastToken
	toast.Text = text
	toast.Visible = true
	task.delay(TOAST_TIME, function()
		if self._toastToken == token then
			toast.Visible = false
		end
	end)
end

--------------------------------------------------------------------------------
-- Actions (send intent only)
--------------------------------------------------------------------------------

function ShopController._buy(self: ShopController, id: Config.UpgradeId)
	local remote = self._buyRemote
	if not remote or self._pending then
		return
	end
	self._pending = true
	task.spawn(function()
		local ok, result = pcall(remote.InvokeServer, remote, id)
		self._pending = false
		if not ok or typeof(result) ~= "table" then
			self:_showToast("Purchase failed, try again")
			return
		end
		local message = (result :: any).message
		self:_showToast(if typeof(message) == "string" then message else "")
		self:_render()
	end)
end

--------------------------------------------------------------------------------
-- UI construction
--------------------------------------------------------------------------------

function ShopController._buildUi(self: ShopController)
	local playerGui = self._player:WaitForChild("PlayerGui")

	local gui = Instance.new("ScreenGui")
	gui.Name = "DropperUI"
	gui.ResetOnSpawn = false
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

	-- Currency counter (top centre)
	local currencyFrame = Instance.new("Frame")
	currencyFrame.Name = "Currency"
	currencyFrame.AnchorPoint = Vector2.new(0.5, 0)
	currencyFrame.Position = UDim2.new(0.5, 0, 0, 12)
	currencyFrame.Size = UDim2.fromOffset(220, 48)
	currencyFrame.BackgroundColor3 = COLORS.panel
	currencyFrame.BackgroundTransparency = 0.15
	corner(currencyFrame, 12)
	local scale = Instance.new("UIScale")
	scale.Parent = currencyFrame
	local currencyLabel = label(currencyFrame, "Amount", "$ 0", UDim2.new(1, -24, 1, -12), UDim2.fromOffset(12, 6), COLORS.accent)
	currencyLabel.Font = Enum.Font.FredokaOne
	currencyLabel.TextXAlignment = Enum.TextXAlignment.Center
	currencyFrame.Parent = gui

	-- Shop button (bottom left; big enough for thumbs)
	local shopButton = Instance.new("TextButton")
	shopButton.Name = "ShopButton"
	shopButton.AnchorPoint = Vector2.new(0, 1)
	shopButton.Position = UDim2.new(0, 16, 1, -16)
	shopButton.Size = UDim2.fromOffset(120, 52)
	shopButton.BackgroundColor3 = COLORS.accent
	shopButton.Font = Enum.Font.FredokaOne
	shopButton.Text = "SHOP (B)"
	shopButton.TextScaled = true
	shopButton.TextColor3 = COLORS.panel
	corner(shopButton, 12)
	shopButton.Parent = gui
	self._maid:Give(shopButton.Activated:Connect(function()
		self:_toggle()
	end))

	-- Shop panel
	local shop = Instance.new("Frame")
	shop.Name = "Shop"
	shop.AnchorPoint = Vector2.new(0.5, 0.5)
	shop.Position = UDim2.fromScale(0.5, 0.5)
	shop.Size = UDim2.new(0.9, 0, 0.7, 0)
	shop.BackgroundColor3 = COLORS.panel
	shop.Visible = false
	corner(shop, 16)
	local sizeLimit = Instance.new("UISizeConstraint")
	sizeLimit.MaxSize = Vector2.new(520, 520)
	sizeLimit.Parent = shop
	shop.Parent = gui

	local title = label(shop, "Title", "UPGRADES", UDim2.new(1, -80, 0, 36), UDim2.fromOffset(16, 10), COLORS.text)
	title.Font = Enum.Font.FredokaOne

	local close = Instance.new("TextButton")
	close.Name = "Close"
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -10, 0, 10)
	close.Size = UDim2.fromOffset(36, 36)
	close.BackgroundColor3 = COLORS.row
	close.Text = "X"
	close.Font = Enum.Font.GothamBold
	close.TextScaled = true
	close.TextColor3 = COLORS.text
	corner(close, 8)
	close.Parent = shop
	self._maid:Give(close.Activated:Connect(function()
		shop.Visible = false
	end))

	local list = Instance.new("ScrollingFrame")
	list.Name = "List"
	list.Position = UDim2.fromOffset(12, 56)
	list.Size = UDim2.new(1, -24, 1, -68)
	list.BackgroundTransparency = 1
	list.BorderSizePixel = 0
	list.ScrollBarThickness = 6
	list.AutomaticCanvasSize = Enum.AutomaticSize.Y
	list.CanvasSize = UDim2.new()
	list.Parent = shop
	local layout = Instance.new("UIListLayout")
	layout.Padding = UDim.new(0, 8)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = list

	for order, id in Config.order() do
		local def = Config.getUpgrade(id)
		local row = Instance.new("Frame")
		row.Name = `Row_{id}`
		row.LayoutOrder = order
		row.Size = UDim2.new(1, -8, 0, 78)
		row.BackgroundColor3 = COLORS.row
		corner(row, 10)

		local levelLabel = label(row, "Level", def.name, UDim2.new(1, -130, 0, 24), UDim2.fromOffset(12, 6), COLORS.text)
		label(row, "Description", def.description, UDim2.new(1, -130, 0, 18), UDim2.fromOffset(12, 32), COLORS.muted)
		local effect = label(row, "Effect", "", UDim2.new(1, -130, 0, 16), UDim2.fromOffset(12, 54), COLORS.accent)

		local buy = Instance.new("TextButton")
		buy.Name = "Buy"
		buy.AnchorPoint = Vector2.new(1, 0.5)
		buy.Position = UDim2.new(1, -10, 0.5, 0)
		buy.Size = UDim2.fromOffset(108, 50)
		buy.Font = Enum.Font.FredokaOne
		buy.TextScaled = true
		buy.TextColor3 = COLORS.text
		corner(buy, 8)
		buy.Parent = row
		self._maid:Give(buy.Activated:Connect(function()
			self:_buy(id)
		end))

		row.Parent = list
		self._rows[id] = { level = levelLabel, effect = effect, buy = buy }
	end

	-- Toast (above the shop button)
	local toast = label(gui, "Toast", "", UDim2.new(0.9, 0, 0, 32), UDim2.new(0.5, 0, 1, -110), COLORS.text)
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.TextXAlignment = Enum.TextXAlignment.Center
	toast.BackgroundTransparency = 0.25
	toast.BackgroundColor3 = COLORS.panel
	toast.Visible = false
	corner(toast, 8)
	local toastLimit = Instance.new("UISizeConstraint")
	toastLimit.MaxSize = Vector2.new(420, 32)
	toastLimit.Parent = toast

	gui.Parent = playerGui
	self._gui = self._maid:Give(gui)
	self._shop = shop
	self._currencyLabel = currencyLabel
	self._currencyScale = scale
	self._toast = toast
end

return ShopController.new()
