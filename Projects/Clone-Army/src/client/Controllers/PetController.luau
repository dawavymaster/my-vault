--!strict
--[[
	PetController (StarterPlayerScripts.Controllers)
	Pets panel (PETS button / P): grid of owned pets, click a card to equip/unequip, Equip Best.
	Hatch reveal pop-up and refusal toasts ("Need 💰 100"). Renders the server's PetInventory;
	sends only intent (EquipPet id + bool, EquipBest).

	Standards: System/Luau-Architecture, System/Security-Standards (intent only; payload
	shape-checked), System/Memory-Management (_uiMaid for the screen, _gridMaid per redraw).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local HudLayout = require(ReplicatedStorage:WaitForChild("HudLayout"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))
local RailButton = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("RailButton"))
local Sfx = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Sfx"))

local TOGGLE_ACTION = "TogglePets"
local REVEAL_TIME = 2.2
local TOAST_TIME = 1.8

type Entry = Remotes.PetEntry

type Fields = {
	_maid: Maid.Maid,
	_uiMaid: Maid.Maid,
	_gridMaid: Maid.Maid,
	_player: Player,
	_pets: { Entry },
	_equipped: { string },
	_slots: number,
	_maxOwned: number,
	_equip: RemoteFunction?,
	_equipBest: RemoteFunction?,
	_delete: RemoteFunction?,
	_armedDelete: string?, -- pet id whose 🗑 was clicked once (second click confirms)
	_panel: Frame?,
	_grid: ScrollingFrame?,
	_header: TextLabel?,
	_reveal: TextLabel?,
	_toast: TextLabel?,
	_vaultLabel: TextLabel?, -- popover beside the Vault rail button (egg list + timers)
	_vaultButton: TextButton?,
	_vaultCaption: TextLabel?, -- rail caption: eggs / slots
	_vault: { { name: string, readyAt: number } }, -- readyAt in local os.clock() time
	_vaultSlots: number,
}

local PetController = {}
PetController.__index = PetController

export type PetController = typeof(setmetatable({} :: Fields, PetController))

function PetController.new(): PetController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_gridMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_pets = {},
		_equipped = {},
		_slots = Pet.BASE_SLOTS,
		_maxOwned = Pet.MAX_OWNED,
		_equip = nil,
		_equipBest = nil,
		_delete = nil,
		_armedDelete = nil,
		_panel = nil,
		_grid = nil,
		_header = nil,
		_reveal = nil,
		_toast = nil,
		_vaultLabel = nil,
		_vaultButton = nil,
		_vaultCaption = nil,
		_vault = {},
		_vaultSlots = Pet.VAULT_SLOTS,
	}
	return setmetatable(self, PetController)
end

function PetController.Init(self: PetController)
	self:_buildUi()
	ContextActionService:BindAction(TOGGLE_ACTION, function(_: string, state: Enum.UserInputState)
		if state == Enum.UserInputState.Begin then
			self:Toggle()
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.P)
	self._maid:Give(function()
		ContextActionService:UnbindAction(TOGGLE_ACTION)
	end)
end

function PetController.Start(self: PetController)
	self._equip = Remotes.waitForFunction("EquipPet")
	self._equipBest = Remotes.waitForFunction("EquipBest")
	self._delete = Remotes.waitForFunction("DeletePet")
	local changed = Remotes.waitFor("PetsChanged")
	if not changed then
		warn("[PetController] PetsChanged remote not found")
		return
	end
	self._maid:Give(changed.OnClientEvent:Connect(function(payload: unknown)
		self:_onInventory(payload)
	end))
	-- Initial pull: the first PetsChanged push may predate this connection.
	local getPets = Remotes.waitForFunction("GetPets")
	if getPets then
		local ok, inventory = pcall(getPets.InvokeServer, getPets)
		if ok then
			self:_onInventory(inventory)
		end
	end
	-- Vault countdowns tick locally between server pushes.
	self._maid:Give(task.spawn(function()
		while true do
			self:_renderVault()
			task.wait(0.5)
		end
	end))
end

function PetController._renderVault(self: PetController)
	local vaultCaption = self._vaultCaption
	if vaultCaption then
		vaultCaption.Text = `{#self._vault}/{self._vaultSlots}`
	end
	local label = self._vaultLabel
	if not label then
		return
	end
	if #self._vault == 0 then
		label.Text = `🥚 Vault 0/{self._vaultSlots}`
		return
	end
	local parts = {}
	local now = os.clock()
	for _, egg in self._vault do
		local left = math.max(0, math.ceil(egg.readyAt - now))
		table.insert(parts, if left > 0 then `{egg.name} {left // 60}:{string.format("%02d", left % 60)}` else `{egg.name} hatching…`)
	end
	label.Text = `🥚 Vault {#self._vault}/{self._vaultSlots}: {table.concat(parts, " · ")}`
end

function PetController.Destroy(self: PetController)
	self._gridMaid:Clean()
	self._uiMaid:Clean()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Server payload
--------------------------------------------------------------------------------

local function validEntry(e: any): boolean
	return typeof(e) == "table"
		and typeof(e.id) == "string"
		and typeof(e.name) == "string"
		and typeof(e.bonus) == "number"
		and typeof(e.zone) == "number"
		and Pet.isRarity(e.rarity)
end

function PetController._onInventory(self: PetController, payload: unknown)
	if typeof(payload) ~= "table" then
		return
	end
	local p = payload :: any
	if typeof(p.pets) ~= "table" or typeof(p.equipped) ~= "table" or typeof(p.slots) ~= "number" then
		return
	end
	local pets: { Entry } = {}
	for _, e in p.pets do
		if validEntry(e) then
			table.insert(pets, e)
		end
	end
	local equipped: { string } = {}
	for _, id in p.equipped do
		if typeof(id) == "string" then
			table.insert(equipped, id)
		end
	end
	self._pets, self._equipped, self._slots = pets, equipped, p.slots
	if typeof(p.maxOwned) == "number" then
		self._maxOwned = p.maxOwned
	end
	if typeof(p.vault) == "table" then
		local vault = {}
		local now = os.clock()
		for _, egg in p.vault do
			if typeof(egg) == "table" and typeof(egg.name) == "string" and typeof(egg.readyIn) == "number" then
				table.insert(vault, { name = egg.name, readyAt = now + egg.readyIn })
			end
		end
		self._vault = vault
	end
	if typeof(p.vaultSlots) == "number" then
		self._vaultSlots = p.vaultSlots
	end
	self:_renderVault()
	if validEntry(p.hatched) then
		self:_showReveal(p.hatched)
	end
	if typeof(p.message) == "string" then
		self:_showToast(p.message)
	end
	self:_renderGrid()
end

--------------------------------------------------------------------------------
-- Actions (intent only)
--------------------------------------------------------------------------------

function PetController.Toggle(self: PetController)
	local panel = self._panel
	if panel then
		panel.Visible = not panel.Visible
		if panel.Visible then
			self:_renderGrid()
		end
	end
end

function PetController._invoke(self: PetController, remote: RemoteFunction?, ...: any)
	if not remote then
		return
	end
	local args = table.pack(...)
	task.spawn(function()
		local ok, success, message = pcall(remote.InvokeServer, remote, table.unpack(args, 1, args.n))
		if ok and success == false and typeof(message) == "string" then
			self:_showToast(message)
		end
	end)
end

--------------------------------------------------------------------------------
-- UI
--------------------------------------------------------------------------------

local function label(name: string, parent: Instance, size: UDim2, pos: UDim2, text: string, color: Color3?): TextLabel
	local l = Instance.new("TextLabel")
	l.Name = name
	l.BackgroundTransparency = 1
	l.Size = size
	l.Position = pos
	l.Font = Enum.Font.FredokaOne
	l.TextScaled = true
	l.TextColor3 = color or Color3.new(1, 1, 1)
	l.TextStrokeTransparency = 0
	l.Text = text
	l.Parent = parent
	return l
end

local function corner(parent: Instance, radius: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

local function button(name: string, parent: Instance, text: string, color: Color3): TextButton
	local b = Instance.new("TextButton")
	b.Name = name
	b.BackgroundColor3 = color
	b.Font = Enum.Font.FredokaOne
	b.TextScaled = true
	b.TextColor3 = Color3.new(1, 1, 1)
	b.TextStrokeTransparency = 0
	b.Text = text
	b.Parent = parent
	corner(b, 10)
	return b
end

function PetController._buildUi(self: PetController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "PetsUI"
	gui.ResetOnSpawn = false
	Responsive.attach(gui, self._uiMaid) -- scales the whole screen down on phones (UiConfig)

	local open = button("PetsButton", gui, "🐾\nPETS", Color3.fromRGB(255, 150, 60))
	local petsSlot = HudLayout.railSlot("Pets")
	open.AnchorPoint, open.Position, open.Size = petsSlot.anchor, petsSlot.pos, petsSlot.size
	RailButton.decorate(open, HudLayout.ICONS.Pets, "PETS")
	self._uiMaid:Give(open.Activated:Connect(function()
		self:Toggle()
	end))

	local panel = Instance.new("Frame")
	panel.Name = "Panel"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromScale(0.6, 0.65)
	panel.BackgroundColor3 = Color3.fromRGB(30, 30, 45)
	panel.BackgroundTransparency = 0.1
	panel.Visible = false
	panel.Parent = gui
	corner(panel, 16)
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(760, 560)
	limit.Parent = panel

	local header = label("Header", panel, UDim2.new(0.6, 0, 0, 40), UDim2.fromOffset(16, 10), "Pets", nil)
	header.TextXAlignment = Enum.TextXAlignment.Left
	self._header = header

	local best = button("EquipBest", panel, "Equip Best", Color3.fromRGB(70, 180, 90))
	best.AnchorPoint = Vector2.new(1, 0)
	best.Position = UDim2.new(1, -60, 0, 10)
	best.Size = UDim2.fromOffset(150, 40)
	self._uiMaid:Give(best.Activated:Connect(function()
		self:_invoke(self._equipBest)
	end))

	local close = button("Close", panel, "X", Color3.fromRGB(200, 60, 60))
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -10, 0, 10)
	close.Size = UDim2.fromOffset(40, 40)
	self._uiMaid:Give(close.Activated:Connect(function()
		panel.Visible = false
	end))

	local grid = Instance.new("ScrollingFrame")
	grid.Name = "Grid"
	grid.Position = UDim2.fromOffset(12, 60)
	grid.Size = UDim2.new(1, -24, 1, -72)
	grid.BackgroundTransparency = 1
	grid.ScrollBarThickness = 8
	grid.AutomaticCanvasSize = Enum.AutomaticSize.Y
	grid.CanvasSize = UDim2.new()
	grid.Parent = panel
	local layout = Instance.new("UIGridLayout")
	layout.CellSize = UDim2.fromOffset(130, 120)
	layout.CellPadding = UDim2.fromOffset(8, 8)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = grid

	local reveal = label("Reveal", gui, UDim2.fromScale(0.7, 0.12), UDim2.fromScale(0.15, 0.35), "", nil)
	reveal.TextTransparency = 1
	reveal.TextStrokeTransparency = 1
	local toast = label("Toast", gui, UDim2.fromScale(0.5, 0.06), UDim2.fromScale(0.25, 0.8), "", Color3.fromRGB(255, 120, 120))
	toast.TextTransparency = 1
	toast.TextStrokeTransparency = 1

	-- Vault: rail button shows the egg count; tapping it opens the egg list beside it.
	local vaultButton = button("VaultButton", gui, "🥚\n0/0", Color3.fromRGB(200, 150, 60))
	local vaultSlot = HudLayout.railSlot("Vault")
	vaultButton.AnchorPoint, vaultButton.Position, vaultButton.Size = vaultSlot.anchor, vaultSlot.pos, vaultSlot.size
	self._vaultCaption = RailButton.decorate(vaultButton, HudLayout.ICONS.Vault, "0/0")
	local pop = HudLayout.railPopover("Vault", 380, 44)
	local vaultLabel = label("Vault", gui, pop.size, pop.pos, "🥚 Vault", Color3.fromRGB(255, 235, 170))
	vaultLabel.AnchorPoint = pop.anchor
	vaultLabel.TextXAlignment = Enum.TextXAlignment.Left
	vaultLabel.BackgroundColor3 = HudLayout.COLORS.panel
	vaultLabel.BackgroundTransparency = 0.15
	vaultLabel.Visible = false
	corner(vaultLabel, 10)
	local vaultPad = Instance.new("UIPadding")
	vaultPad.PaddingLeft, vaultPad.PaddingRight = UDim.new(0, 10), UDim.new(0, 10)
	vaultPad.PaddingTop, vaultPad.PaddingBottom = UDim.new(0, 6), UDim.new(0, 6)
	vaultPad.Parent = vaultLabel
	self._uiMaid:Give(vaultButton.Activated:Connect(function()
		vaultLabel.Visible = not vaultLabel.Visible
	end))

	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._panel, self._grid, self._reveal, self._toast = panel, grid, reveal, toast
	self._vaultLabel, self._vaultButton = vaultLabel, vaultButton
	self:_renderVault()
end

function PetController._renderGrid(self: PetController)
	local grid, header, panel = self._grid, self._header, self._panel
	if not (grid and header and panel) then
		return
	end
	header.Text = `Pets {#self._pets}/{self._maxOwned} · Equipped {#self._equipped}/{self._slots}`
	if not panel.Visible then
		return -- redraw cards only while open
	end
	self._gridMaid:Clean()

	local sorted = table.clone(self._pets)
	table.sort(sorted, function(a: Entry, b: Entry): boolean
		local ea, eb = table.find(self._equipped, a.id) ~= nil, table.find(self._equipped, b.id) ~= nil
		if ea ~= eb then
			return ea
		end
		if a.bonus ~= b.bonus then
			return a.bonus > b.bonus
		end
		return a.id < b.id
	end)

	for i, e in sorted do
		local equipped = table.find(self._equipped, e.id) ~= nil
		local info = Pet.get(e.rarity)
		local card = Instance.new("TextButton")
		card.Name = e.id
		card.LayoutOrder = i
		card.Text = ""
		card.AutoButtonColor = true
		card.BackgroundColor3 = info.color:Lerp(Color3.new(0, 0, 0), 0.55)
		corner(card, 12)
		local stroke = Instance.new("UIStroke")
		stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		stroke.Thickness = if equipped then 4 else 2
		stroke.Color = if equipped then Color3.fromRGB(120, 255, 120) else info.color
		stroke.Parent = card
		label("Name", card, UDim2.new(1, -8, 0.3, 0), UDim2.fromOffset(4, 6), e.name, nil)
		label("Rarity", card, UDim2.new(1, -8, 0.2, 0), UDim2.new(0, 4, 0.35, 0), e.rarity, info.color)
		label("Bonus", card, UDim2.new(1, -8, 0.22, 0), UDim2.new(0, 4, 0.58, 0), Pet.bonusText(e.bonus), Color3.fromRGB(150, 255, 170))
		if equipped then
			label("Equipped", card, UDim2.new(1, -8, 0.16, 0), UDim2.new(0, 4, 0.82, 0), "EQUIPPED", Color3.fromRGB(120, 255, 120))
		end
		if not equipped then
			local armed = self._armedDelete == e.id
			local del = button("Delete", card, if armed then "Sure?" else "🗑", Color3.fromRGB(170, 50, 50))
			del.AnchorPoint = Vector2.new(1, 0)
			del.Position = UDim2.new(1, -4, 0, 4)
			del.Size = if armed then UDim2.fromOffset(54, 26) else UDim2.fromOffset(26, 26)
			del.ZIndex = 2
			self._gridMaid:Give(del.Activated:Connect(function()
				if self._armedDelete == e.id then
					self._armedDelete = nil
					self:_invoke(self._delete, e.id)
				else
					self._armedDelete = e.id
					self:_renderGrid()
					task.delay(3, function()
						if self._armedDelete == e.id then
							self._armedDelete = nil
							self:_renderGrid()
						end
					end)
				end
			end))
		end
		card.Parent = grid
		self._gridMaid:Give(card)
		self._gridMaid:Give(card.Activated:Connect(function()
			self:_invoke(self._equip, e.id, not equipped)
		end))
	end
end

function PetController._showReveal(self: PetController, e: Entry)
	local reveal = self._reveal
	if not reveal then
		return
	end
	Sfx.play("hatch")
	local info = Pet.get(e.rarity)
	reveal.Text = `🥚 {e.name}! ({e.rarity} {Pet.bonusText(e.bonus)})`
	reveal.TextColor3 = info.color
	reveal.TextTransparency = 0
	reveal.TextStrokeTransparency = 0
	reveal.Size = UDim2.fromScale(0.4, 0.07)
	TweenService:Create(reveal, TweenInfo.new(0.25, Enum.EasingStyle.Back), { Size = UDim2.fromScale(0.7, 0.12) }):Play()
	TweenService:Create(reveal, TweenInfo.new(0.6, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, REVEAL_TIME), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	}):Play()
end

function PetController._showToast(self: PetController, message: string)
	local toast = self._toast
	if not toast then
		return
	end
	toast.Text = message
	toast.TextTransparency = 0
	toast.TextStrokeTransparency = 0
	TweenService:Create(toast, TweenInfo.new(0.5, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, TOAST_TIME), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	}):Play()
end

return PetController.new()
