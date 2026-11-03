--!strict
--[[
	DroneInventoryController (StarterPlayerScripts.Controllers)
	Drone hangar UI, built in code:
	  DroneUI (ScreenGui)
	    DronesButton (TextButton)   bottom right, above the Overclock widget (also G / gamepad L1)
	    Panel (Frame)               header (owned n/MAX, equipped k/3, total boost), close button
	      Grid (ScrollingFrame)     one card per drone: name in rarity colour, boost, hatch date, EQUIP/UNEQUIP
	    Toast (TextLabel)           hatch results and server messages

	Read-only reflection of the server: the inventory comes from GetDrones (first open) and
	DronesChanged (pushed after every hatch / equip). Clicking EQUIP only sends EquipDrone(id, bool);
	the server checks ownership, the cap and duplicates, then pushes the new inventory, which is
	what re-renders the cards. Nothing here changes state locally.

	Standards: System/Security-Standards (intent only; payload shape-checked), System/Memory-Management
	(Maid owns the ScreenGui; card connections die with the cards), System/Tech-Stack §4.
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local DroneConfig = require(ReplicatedStorage:WaitForChild("DroneConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local TOGGLE_ACTION = "ToggleDroneHangar"
local TOAST_TIME = 2.5

local COLORS = {
	panel = Color3.fromRGB(24, 26, 36),
	card = Color3.fromRGB(38, 41, 56),
	text = Color3.fromRGB(240, 240, 245),
	muted = Color3.fromRGB(160, 165, 185),
	equip = Color3.fromRGB(70, 190, 100),
	unequip = Color3.fromRGB(190, 80, 70),
	cannot = Color3.fromRGB(80, 82, 95),
	accent = Color3.fromRGB(150, 90, 255),
}

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_equipRemote: RemoteFunction?,
	_stateRemote: RemoteFunction?,
	_panel: Frame?,
	_grid: ScrollingFrame?,
	_header: TextLabel?,
	_toast: TextLabel?,
	_inventory: Remotes.DroneInventory?,
	_pending: boolean,
	_toastToken: number,
}

local DroneInventoryController = {}
DroneInventoryController.__index = DroneInventoryController

export type DroneInventoryController = typeof(setmetatable({} :: Fields, DroneInventoryController))

function DroneInventoryController.new(): DroneInventoryController
	local self: Fields = {
		_maid = Maid.new(),
		_player = Players.LocalPlayer,
		_equipRemote = nil,
		_stateRemote = nil,
		_panel = nil,
		_grid = nil,
		_header = nil,
		_toast = nil,
		_inventory = nil,
		_pending = false,
		_toastToken = 0,
	}
	return setmetatable(self, DroneInventoryController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function DroneInventoryController.Init(self: DroneInventoryController)
	ContextActionService:BindAction(TOGGLE_ACTION, function(_: string, inputState: Enum.UserInputState)
		if inputState == Enum.UserInputState.Begin then
			self:_toggle()
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.G, Enum.KeyCode.ButtonL1)
	self._maid:Give(function()
		ContextActionService:UnbindAction(TOGGLE_ACTION)
	end)
end

function DroneInventoryController.Start(self: DroneInventoryController)
	self:_buildUi()

	local equip = Remotes.waitFor("EquipDrone")
	local state = Remotes.waitFor("GetDrones")
	local changed = Remotes.waitFor("DronesChanged")
	if equip and equip:IsA("RemoteFunction") then
		self._equipRemote = equip
	end
	if state and state:IsA("RemoteFunction") then
		self._stateRemote = state
	end
	if changed and changed:IsA("RemoteEvent") then
		self._maid:Give(changed.OnClientEvent:Connect(function(payload: unknown)
			self:_onPayload(payload)
		end))
	else
		warn("[DroneInventoryController] drone remotes not found")
	end
end

function DroneInventoryController.Destroy(self: DroneInventoryController)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Server data (display copy only)
--------------------------------------------------------------------------------

-- Shape-checks a server payload; drops anything malformed instead of trusting it.
local function parse(payload: unknown): Remotes.DroneInventory?
	if typeof(payload) ~= "table" then
		return nil
	end
	local p = payload :: { [string]: any }
	if typeof(p.drones) ~= "table" or typeof(p.equipped) ~= "table" then
		return nil
	end
	local function record(raw: any): Remotes.DroneRecord?
		if
			typeof(raw) == "table"
			and typeof(raw.id) == "string"
			and DroneConfig.isRarity(raw.rarity)
			and typeof(raw.hatchedAt) == "number"
		then
			return { id = raw.id, rarity = raw.rarity, hatchedAt = raw.hatchedAt }
		end
		return nil
	end
	local drones: { Remotes.DroneRecord } = {}
	for _, raw in p.drones do
		local r = record(raw)
		if r then
			table.insert(drones, r)
		end
	end
	local equipped: { string } = {}
	for _, id in p.equipped do
		if typeof(id) == "string" then
			table.insert(equipped, id)
		end
	end
	return {
		drones = drones,
		equipped = equipped,
		hatched = record(p.hatched),
		message = if typeof(p.message) == "string" then p.message else nil,
	}
end

function DroneInventoryController._onPayload(self: DroneInventoryController, payload: unknown)
	local inv = parse(payload)
	if not inv then
		return
	end
	self._inventory = inv
	if inv.hatched then
		local def = DroneConfig.get(inv.hatched.rarity)
		self:_showToast(`Hatched a {def.name}! ({DroneConfig.boostText(def.id)})`, def.color)
	elseif inv.message then
		self:_showToast(inv.message, COLORS.text)
	end
	self:_render()
end

function DroneInventoryController._fetch(self: DroneInventoryController)
	local remote = self._stateRemote
	if not remote then
		return
	end
	local ok, result = pcall(remote.InvokeServer, remote)
	if ok then
		local inv = parse(result)
		if inv then
			self._inventory = inv
			self:_render()
		end
	end
end

--------------------------------------------------------------------------------
-- Rendering
--------------------------------------------------------------------------------

function DroneInventoryController._render(self: DroneInventoryController)
	local grid, header, inv = self._grid, self._header, self._inventory
	if not (grid and header and inv) then
		return
	end

	local isEquipped: { [string]: boolean } = {}
	local rarities: { string } = {}
	local byId: { [string]: Remotes.DroneRecord } = {}
	for _, d in inv.drones do
		byId[d.id] = d
	end
	for _, id in inv.equipped do
		isEquipped[id] = true
		local d = byId[id]
		if d then
			table.insert(rarities, d.rarity)
		end
	end
	local boosts = DroneConfig.computeBoosts(rarities) -- display only; the server computed its own
	header.Text = `Drones {#inv.drones}/{DroneConfig.MAX_OWNED} · Equipped {#inv.equipped}/{DroneConfig.MAX_EQUIPPED} · Ore +{math.round(
		boosts.ore * 100
	)}% · Speed +{math.round(boosts.speed * 100)}%`

	-- Equipped first, then rarest, then newest.
	local rank: { [string]: number } = {}
	for i, id in DroneConfig.order() do
		rank[id] = i
	end
	local sorted = table.clone(inv.drones)
	table.sort(sorted, function(a, b)
		local ea, eb = isEquipped[a.id] == true, isEquipped[b.id] == true
		if ea ~= eb then
			return ea
		end
		if rank[a.rarity] ~= rank[b.rarity] then
			return rank[a.rarity] > rank[b.rarity]
		end
		return a.hatchedAt > b.hatchedAt
	end)

	-- Rebuilt per server push (a handful per minute at most); destroying a card drops its connections.
	for _, child in grid:GetChildren() do
		if child:IsA("Frame") then
			child:Destroy()
		end
	end
	local full = #inv.equipped >= DroneConfig.MAX_EQUIPPED
	for order, d in sorted do
		self:_card(grid, d, order, isEquipped[d.id] == true, full)
	end
end

function DroneInventoryController._card(
	self: DroneInventoryController,
	grid: ScrollingFrame,
	d: Remotes.DroneRecord,
	order: number,
	equipped: boolean,
	full: boolean
)
	local def = DroneConfig.get(d.rarity)
	local card = Instance.new("Frame")
	card.Name = `Drone_{d.id}`
	card.LayoutOrder = order
	card.BackgroundColor3 = COLORS.card
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 10)
	c.Parent = card
	local stroke = Instance.new("UIStroke")
	stroke.Color = def.color
	stroke.Thickness = if equipped then 3 else 1
	stroke.Parent = card

	local function line(name: string, text: string, y: number, h: number, color: Color3, font: Enum.Font)
		local l = Instance.new("TextLabel")
		l.Name = name
		l.BackgroundTransparency = 1
		l.Position = UDim2.fromOffset(8, y)
		l.Size = UDim2.new(1, -16, 0, h)
		l.Font = font
		l.TextScaled = true
		l.TextColor3 = color
		l.Text = text
		l.Parent = card
	end
	line("Name", def.name, 6, 22, def.color, Enum.Font.FredokaOne)
	line("Boost", DroneConfig.boostText(def.id), 30, 16, COLORS.text, Enum.Font.GothamMedium)
	line("Hatched", os.date("Hatched %b %d", d.hatchedAt), 48, 14, COLORS.muted, Enum.Font.Gotham)

	local button = Instance.new("TextButton")
	button.Name = "Equip"
	button.AnchorPoint = Vector2.new(0.5, 1)
	button.Position = UDim2.new(0.5, 0, 1, -8)
	button.Size = UDim2.new(1, -16, 0, 32)
	button.Font = Enum.Font.FredokaOne
	button.TextScaled = true
	button.TextColor3 = COLORS.text
	local bc = Instance.new("UICorner")
	bc.CornerRadius = UDim.new(0, 8)
	bc.Parent = button
	if equipped then
		button.Text = "UNEQUIP"
		button.BackgroundColor3 = COLORS.unequip
	elseif full then
		button.Text = "3/3 EQUIPPED"
		button.BackgroundColor3 = COLORS.cannot
	else
		button.Text = "EQUIP"
		button.BackgroundColor3 = COLORS.equip
	end
	button.Parent = card
	button.Activated:Connect(function() -- dies with the card on the next render
		self:_requestEquip(d.id, not equipped)
	end)
	card.Parent = grid
end

--------------------------------------------------------------------------------
-- Actions (send intent only)
--------------------------------------------------------------------------------

function DroneInventoryController._requestEquip(self: DroneInventoryController, id: string, equip: boolean)
	local remote = self._equipRemote
	if not remote or self._pending then
		return
	end
	self._pending = true
	task.spawn(function()
		local ok, success, message = pcall(remote.InvokeServer, remote, id, equip)
		self._pending = false
		if not ok then
			self:_showToast("Request failed, try again", COLORS.text)
		elseif success ~= true then
			self:_showToast(if typeof(message) == "string" then message else "Refused", COLORS.text)
		end
		-- On success the server already pushed DronesChanged, which re-renders.
	end)
end

function DroneInventoryController._toggle(self: DroneInventoryController)
	local panel = self._panel
	if not panel then
		return
	end
	panel.Visible = not panel.Visible
	if panel.Visible then
		task.spawn(self._fetch, self)
	end
end

function DroneInventoryController._showToast(self: DroneInventoryController, text: string, color: Color3)
	local toast = self._toast
	if not toast then
		return
	end
	self._toastToken += 1
	local token = self._toastToken
	toast.Text = text
	toast.TextColor3 = color
	toast.Visible = true
	task.delay(TOAST_TIME, function()
		if self._toastToken == token then
			toast.Visible = false
		end
	end)
end

--------------------------------------------------------------------------------
-- UI construction
--------------------------------------------------------------------------------

function DroneInventoryController._buildUi(self: DroneInventoryController)
	local playerGui = self._player:WaitForChild("PlayerGui")

	local gui = Instance.new("ScreenGui")
	gui.Name = "DroneUI"
	gui.ResetOnSpawn = false
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

	local open = Instance.new("TextButton")
	open.Name = "DronesButton"
	open.AnchorPoint = Vector2.new(1, 1)
	open.Position = UDim2.new(1, -16, 1, -108) -- above the Overclock widget (80 px at y -16)
	open.Size = UDim2.fromOffset(170, 44)
	open.BackgroundColor3 = COLORS.accent
	open.Font = Enum.Font.FredokaOne
	open.Text = "DRONES (G)"
	open.TextScaled = true
	open.TextColor3 = COLORS.text
	local oc = Instance.new("UICorner")
	oc.CornerRadius = UDim.new(0, 12)
	oc.Parent = open
	open.Parent = gui
	self._maid:Give(open.Activated:Connect(function()
		self:_toggle()
	end))

	local panel = Instance.new("Frame")
	panel.Name = "Panel"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.new(0.5, 0, 0.5, 30)
	panel.Size = UDim2.new(0.92, 0, 1, -150)
	panel.BackgroundColor3 = COLORS.panel
	panel.Visible = false
	local pc = Instance.new("UICorner")
	pc.CornerRadius = UDim.new(0, 16)
	pc.Parent = panel
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(620, 600)
	limit.Parent = panel
	panel.Parent = gui

	local title = Instance.new("TextLabel")
	title.Name = "Title"
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(16, 10)
	title.Size = UDim2.new(1, -80, 0, 32)
	title.Font = Enum.Font.FredokaOne
	title.TextScaled = true
	title.TextXAlignment = Enum.TextXAlignment.Left
	title.TextColor3 = COLORS.text
	title.Text = "DRONE HANGAR"
	title.Parent = panel

	local header = Instance.new("TextLabel")
	header.Name = "Header"
	header.BackgroundTransparency = 1
	header.Position = UDim2.fromOffset(16, 44)
	header.Size = UDim2.new(1, -32, 0, 20)
	header.Font = Enum.Font.GothamMedium
	header.TextScaled = true
	header.TextXAlignment = Enum.TextXAlignment.Left
	header.TextColor3 = COLORS.muted
	header.Text = "Hatch drones at the Drone Pod"
	header.Parent = panel

	local close = Instance.new("TextButton")
	close.Name = "Close"
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -10, 0, 10)
	close.Size = UDim2.fromOffset(36, 36)
	close.BackgroundColor3 = COLORS.card
	close.Text = "X"
	close.Font = Enum.Font.GothamBold
	close.TextScaled = true
	close.TextColor3 = COLORS.text
	local cc = Instance.new("UICorner")
	cc.CornerRadius = UDim.new(0, 8)
	cc.Parent = close
	close.Parent = panel
	self._maid:Give(close.Activated:Connect(function()
		panel.Visible = false
	end))

	local grid = Instance.new("ScrollingFrame")
	grid.Name = "Grid"
	grid.Position = UDim2.fromOffset(12, 74)
	grid.Size = UDim2.new(1, -24, 1, -86)
	grid.BackgroundTransparency = 1
	grid.BorderSizePixel = 0
	grid.ScrollBarThickness = 6
	grid.AutomaticCanvasSize = Enum.AutomaticSize.Y
	grid.CanvasSize = UDim2.new()
	grid.Parent = panel
	local layout = Instance.new("UIGridLayout")
	layout.CellSize = UDim2.fromOffset(170, 110)
	layout.CellPadding = UDim2.fromOffset(10, 10)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = grid

	local toast = Instance.new("TextLabel")
	toast.Name = "Toast"
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.new(0.5, 0, 0, 108)
	toast.Size = UDim2.new(0.9, 0, 0, 34)
	toast.BackgroundColor3 = COLORS.panel
	toast.BackgroundTransparency = 0.1
	toast.Font = Enum.Font.FredokaOne
	toast.TextScaled = true
	toast.Visible = false
	toast.ZIndex = 5
	local tc = Instance.new("UICorner")
	tc.CornerRadius = UDim.new(0, 8)
	tc.Parent = toast
	local toastLimit = Instance.new("UISizeConstraint")
	toastLimit.MaxSize = Vector2.new(460, 34)
	toastLimit.Parent = toast
	toast.Parent = gui

	gui.Parent = playerGui
	self._maid:Give(gui)
	self._panel = panel
	self._grid = grid
	self._header = header
	self._toast = toast
end

return DroneInventoryController.new()
