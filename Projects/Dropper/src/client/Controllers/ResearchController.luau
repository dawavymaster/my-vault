--!strict
--[[
	ResearchController (StarterPlayerScripts.Controllers)
	Research Terminal UI: the Research Tech Tree drawn as cards with connector lines.
	  ResearchUI (ScreenGui)
	    ResearchButton (TextButton)   bottom left, above SHOP: opens the panel (also R key / gamepad X)
	    Panel (Frame)                 title, Research Data, close button, Toast
	      Tree (ScrollingFrame)       Lines (connectors) + Node_<Id> cards

	Layout: depth = number of RequiredNode hops from a root (top to bottom); siblings at the same
	depth sit side by side. Lines go from a node's RequiredNode (bottom centre) to the node (top
	centre), so branches show as soon as two nodes share a prerequisite.

	Card states come from the SERVER (GetResearchTree), never from local math:
	  Owned         teal, check mark
	  Purchasable   green outline, clickable
	  Unaffordable  amber: prerequisite met, not enough Research Data
	  Locked        grey: prerequisite missing
	Clicking a Purchasable card invokes PurchaseResearchNode, shows the server's message, then
	re-fetches the state. The server re-checks everything; the client never decides.

	Standards: System/Security-Standards (intent only; server replies shape-checked),
	System/Memory-Management (Maid owns the ScreenGui, connections and action binding),
	System/Tech-Stack §4 (keyboard, touch and gamepad).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local TOGGLE_ACTION = "ToggleResearchTree"
local TOAST_TIME = 2
local REFRESH_THROTTLE = 1 -- seconds between automatic re-fetches while the panel is open

local CARD_W, CARD_H = 220, 104
local GAP_X, GAP_Y = 28, 44
local LINE_W = 4

local COLORS = {
	panel = Color3.fromRGB(22, 26, 38),
	text = Color3.fromRGB(240, 240, 245),
	muted = Color3.fromRGB(160, 165, 185),
	research = Color3.fromRGB(90, 220, 255),
	owned = Color3.fromRGB(40, 150, 140),
	purchasable = Color3.fromRGB(45, 120, 70),
	purchasableStroke = Color3.fromRGB(120, 255, 150),
	unaffordable = Color3.fromRGB(110, 85, 35),
	locked = Color3.fromRGB(55, 58, 68),
	lineOn = Color3.fromRGB(90, 220, 255),
	lineOff = Color3.fromRGB(75, 78, 90),
}

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Card = {
	frame: TextButton,
	stroke: UIStroke,
	status: TextLabel,
	line: Frame?, -- connector from the RequiredNode
}

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_purchaseRemote: RemoteFunction?,
	_stateRemote: RemoteFunction?,
	_panel: Frame?,
	_researchLabel: TextLabel?,
	_toast: TextLabel?,
	_cards: { [string]: Card },
	_states: { [string]: Remotes.ResearchNodeState },
	_pending: boolean, -- a request is in flight
	_lastRefresh: number,
	_toastToken: number,
}

local ResearchController = {}
ResearchController.__index = ResearchController

export type ResearchController = typeof(setmetatable({} :: Fields, ResearchController))

function ResearchController.new(): ResearchController
	local self: Fields = {
		_maid = Maid.new(),
		_player = Players.LocalPlayer,
		_purchaseRemote = nil,
		_stateRemote = nil,
		_panel = nil,
		_researchLabel = nil,
		_toast = nil,
		_cards = {},
		_states = {},
		_pending = false,
		_lastRefresh = 0,
		_toastToken = 0,
	}
	return setmetatable(self, ResearchController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function ResearchController.Init(self: ResearchController)
	ContextActionService:BindAction(TOGGLE_ACTION, function(_: string, inputState: Enum.UserInputState)
		if inputState == Enum.UserInputState.Begin then
			self:_toggle()
		end
		return Enum.ContextActionResult.Pass
	end, false, Enum.KeyCode.R, Enum.KeyCode.ButtonX)
	self._maid:Give(function()
		ContextActionService:UnbindAction(TOGGLE_ACTION)
	end)
end

function ResearchController.Start(self: ResearchController)
	self:_buildUi()

	local purchase = Remotes.waitFor("PurchaseResearchNode")
	local state = Remotes.waitFor("GetResearchTree")
	if purchase and purchase:IsA("RemoteFunction") and state and state:IsA("RemoteFunction") then
		self._purchaseRemote = purchase
		self._stateRemote = state
	else
		warn("[ResearchController] research remotes not found")
	end

	-- New Research Data can turn a card Purchasable: re-ask the server (throttled) while open.
	local leaderstats = self._player:WaitForChild("leaderstats")
	local research = leaderstats:WaitForChild("Research Data") :: NumberValue
	self._maid:Give(research.Changed:Connect(function()
		local label = self._researchLabel
		if label then
			label.Text = `Research Data: {Config.formatNumber(research.Value)}`
		end
		local panel = self._panel
		if panel and panel.Visible and os.clock() - self._lastRefresh >= REFRESH_THROTTLE then
			self:_refresh()
		end
	end))
end

function ResearchController.Destroy(self: ResearchController)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Server state (display copy only)
--------------------------------------------------------------------------------

local VALID_STATES: { [string]: boolean } = { Owned = true, Purchasable = true, Unaffordable = true, Locked = true }

-- Fetches the tree state and re-renders. Yields; call from a spawned thread or an event handler.
function ResearchController._refresh(self: ResearchController)
	local remote = self._stateRemote
	if not remote then
		return
	end
	self._lastRefresh = os.clock()
	local ok, result = pcall(remote.InvokeServer, remote)
	if not ok or typeof(result) ~= "table" then
		return -- nil = server throttled us or profile still loading: keep the last copy
	end
	local nodes = (result :: any).nodes
	if typeof(nodes) ~= "table" then
		return
	end
	for _, id in Config.researchOrder() do
		local s = (nodes :: any)[id]
		if typeof(s) == "string" and VALID_STATES[s] then
			self._states[id] = s :: Remotes.ResearchNodeState
		end
	end
	local amount = (result :: any).research
	if typeof(amount) == "number" and self._researchLabel then
		self._researchLabel.Text = `Research Data: {Config.formatNumber(amount)}`
	end
	self:_render()
end

function ResearchController._render(self: ResearchController)
	for id, card in self._cards do
		local s = self._states[id] or "Locked"
		local stroke = card.stroke
		stroke.Thickness = 2
		if s == "Owned" then
			card.frame.BackgroundColor3 = COLORS.owned
			stroke.Color = COLORS.research
			card.status.Text = "✓ RESEARCHED"
		elseif s == "Purchasable" then
			card.frame.BackgroundColor3 = COLORS.purchasable
			stroke.Color = COLORS.purchasableStroke
			stroke.Thickness = 3
			card.status.Text = `RESEARCH: {Config.formatNumber(Config.getResearchNode(id).Cost)} RD`
		elseif s == "Unaffordable" then
			card.frame.BackgroundColor3 = COLORS.unaffordable
			stroke.Color = COLORS.unaffordable
			card.status.Text = `NEED {Config.formatNumber(Config.getResearchNode(id).Cost)} RD`
		else
			card.frame.BackgroundColor3 = COLORS.locked
			stroke.Color = COLORS.locked
			local required = Config.getResearchNode(id).RequiredNode
			card.status.Text = if required then `LOCKED: needs {Config.getResearchNode(required).Name}` else "LOCKED"
		end
		card.frame.AutoButtonColor = s == "Purchasable"
		local line = card.line
		if line then
			local required = Config.getResearchNode(id).RequiredNode
			line.BackgroundColor3 = if required and self._states[required] == "Owned" then COLORS.lineOn else COLORS.lineOff
		end
	end
end

--------------------------------------------------------------------------------
-- Actions (send intent only)
--------------------------------------------------------------------------------

function ResearchController._purchase(self: ResearchController, id: string)
	local remote = self._purchaseRemote
	if not remote or self._pending or self._states[id] ~= "Purchasable" then
		return -- display hint only; the server is the one that really checks
	end
	self._pending = true
	task.spawn(function()
		local ok, success, message = pcall(remote.InvokeServer, remote, id)
		self._pending = false
		if not ok then
			self:_showToast("Research failed, try again")
		else
			local text = if typeof(message) == "string" then message else ""
			self:_showToast(if success == true then `✓ {text}` else text)
		end
		self:_refresh() -- always mirror the server after a response
	end)
end

function ResearchController._toggle(self: ResearchController)
	local panel = self._panel
	if not panel then
		return
	end
	panel.Visible = not panel.Visible
	if panel.Visible then
		task.spawn(self._refresh, self)
	end
end

function ResearchController._showToast(self: ResearchController, text: string)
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
-- UI construction
--------------------------------------------------------------------------------

local function corner(parent: Instance, radius: number)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

local function text(parent: Instance, name: string, size: UDim2, pos: UDim2, color: Color3, font: Enum.Font): TextLabel
	local l = Instance.new("TextLabel")
	l.Name = name
	l.BackgroundTransparency = 1
	l.Size = size
	l.Position = pos
	l.Font = font
	l.TextColor3 = color
	l.TextScaled = true
	l.TextXAlignment = Enum.TextXAlignment.Left
	l.Parent = parent
	return l
end

-- Depth (hops to a root) and column for every node; generic, so a branching tree also lays out.
local function layout(): ({ [string]: Vector2 }, number, number)
	local depthOf: { [string]: number } = {}
	local columnsAt: { [number]: number } = {}
	local positions: { [string]: Vector2 } = {}
	local maxDepth, maxCols = 0, 0
	for _, id in Config.researchOrder() do -- root first, so the parent's depth is known
		local required = Config.getResearchNode(id).RequiredNode
		local depth = if required then (depthOf[required] or 0) + 1 else 0
		depthOf[id] = depth
		local col = (columnsAt[depth] or 0) + 1
		columnsAt[depth] = col
		positions[id] = Vector2.new(col - 1, depth)
		maxDepth = math.max(maxDepth, depth)
		maxCols = math.max(maxCols, col)
	end
	return positions, maxCols, maxDepth + 1
end

-- A straight bar from a to b (pixels, canvas space): placed at the midpoint and rotated.
local function connector(parent: Instance, a: Vector2, b: Vector2): Frame
	local delta = b - a
	local line = Instance.new("Frame")
	line.Name = "Line"
	line.AnchorPoint = Vector2.new(0.5, 0.5)
	line.Position = UDim2.fromOffset((a.X + b.X) / 2, (a.Y + b.Y) / 2)
	line.Size = UDim2.fromOffset(delta.Magnitude, LINE_W)
	line.Rotation = math.deg(math.atan2(delta.Y, delta.X))
	line.BorderSizePixel = 0
	line.BackgroundColor3 = COLORS.lineOff
	line.ZIndex = 1
	line.Parent = parent
	return line
end

function ResearchController._buildUi(self: ResearchController)
	local playerGui = self._player:WaitForChild("PlayerGui")

	local gui = Instance.new("ScreenGui")
	gui.Name = "ResearchUI"
	gui.ResetOnSpawn = false
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

	-- Open button above ShopController's SHOP button (bottom left, 52 px tall at y -16).
	local open = Instance.new("TextButton")
	open.Name = "ResearchButton"
	open.AnchorPoint = Vector2.new(0, 1)
	open.Position = UDim2.new(0, 16, 1, -80)
	open.Size = UDim2.fromOffset(120, 52)
	open.BackgroundColor3 = COLORS.research
	open.Font = Enum.Font.FredokaOne
	open.Text = "RESEARCH (R)"
	open.TextScaled = true
	open.TextColor3 = COLORS.panel
	corner(open, 12)
	open.Parent = gui
	self._maid:Give(open.Activated:Connect(function()
		self:_toggle()
	end))

	local panel = Instance.new("Frame")
	panel.Name = "Panel"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.new(0.5, 0, 0.5, 30) -- clears the Currency / RD counters at the top
	panel.Size = UDim2.new(0.92, 0, 1, -150)
	panel.BackgroundColor3 = COLORS.panel
	panel.Visible = false
	corner(panel, 16)
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(560, 640)
	limit.Parent = panel
	panel.Parent = gui

	text(panel, "Title", UDim2.new(1, -80, 0, 34), UDim2.fromOffset(16, 10), COLORS.text, Enum.Font.FredokaOne).Text =
		"RESEARCH TERMINAL"
	local researchLabel =
		text(panel, "Research", UDim2.new(1, -80, 0, 22), UDim2.fromOffset(16, 46), COLORS.research, Enum.Font.GothamMedium)
	researchLabel.Text = "Research Data: 0"

	local close = Instance.new("TextButton")
	close.Name = "Close"
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -10, 0, 10)
	close.Size = UDim2.fromOffset(36, 36)
	close.BackgroundColor3 = COLORS.locked
	close.Text = "X"
	close.Font = Enum.Font.GothamBold
	close.TextScaled = true
	close.TextColor3 = COLORS.text
	corner(close, 8)
	close.Parent = panel
	self._maid:Give(close.Activated:Connect(function()
		panel.Visible = false
	end))

	-- Tree canvas: fixed pixel layout inside a ScrollingFrame (scrolls both ways on small screens).
	local positions, cols, rows = layout()
	local canvasW = cols * CARD_W + (cols - 1) * GAP_X + 32
	local canvasH = rows * CARD_H + (rows - 1) * GAP_Y + 32

	local tree = Instance.new("ScrollingFrame")
	tree.Name = "Tree"
	tree.Position = UDim2.fromOffset(12, 80)
	tree.Size = UDim2.new(1, -24, 1, -92)
	tree.BackgroundTransparency = 1
	tree.BorderSizePixel = 0
	tree.ScrollBarThickness = 6
	tree.CanvasSize = UDim2.fromOffset(canvasW, canvasH)
	tree.ScrollingDirection = Enum.ScrollingDirection.XY
	tree.Parent = panel

	local function topLeft(id: string): Vector2
		local p = positions[id]
		return Vector2.new(16 + p.X * (CARD_W + GAP_X), 16 + p.Y * (CARD_H + GAP_Y))
	end

	for _, id in Config.researchOrder() do
		local node = Config.getResearchNode(id)
		local origin = topLeft(id)

		local card = Instance.new("TextButton")
		card.Name = `Node_{id}`
		card.Text = ""
		card.Position = UDim2.fromOffset(origin.X, origin.Y)
		card.Size = UDim2.fromOffset(CARD_W, CARD_H)
		card.BackgroundColor3 = COLORS.locked
		card.ZIndex = 2
		corner(card, 10)
		local stroke = Instance.new("UIStroke")
		stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		stroke.Thickness = 2
		stroke.Color = COLORS.locked
		stroke.Parent = card

		local name = text(card, "Name", UDim2.new(1, -16, 0, 22), UDim2.fromOffset(8, 6), COLORS.text, Enum.Font.FredokaOne)
		name.Text = node.Name
		name.ZIndex = 3
		local desc = text(card, "Description", UDim2.new(1, -16, 0, 30), UDim2.fromOffset(8, 30), COLORS.muted, Enum.Font.Gotham)
		desc.Text = node.Description
		desc.TextWrapped = true
		desc.ZIndex = 3
		local effect =
			text(card, "Effect", UDim2.new(1, -16, 0, 16), UDim2.fromOffset(8, 62), COLORS.research, Enum.Font.GothamMedium)
		effect.Text = Config.researchEffectText(id)
		effect.ZIndex = 3
		local status = text(card, "Status", UDim2.new(1, -16, 0, 18), UDim2.fromOffset(8, 81), COLORS.text, Enum.Font.GothamBold)
		status.ZIndex = 3
		card.Parent = tree

		local line: Frame? = nil
		local required = node.RequiredNode
		if required then
			local parentTop = topLeft(required)
			line = connector(
				tree,
				Vector2.new(parentTop.X + CARD_W / 2, parentTop.Y + CARD_H),
				Vector2.new(origin.X + CARD_W / 2, origin.Y)
			)
		end

		self._maid:Give(card.Activated:Connect(function()
			self:_purchase(id)
		end))
		self._cards[id] = { frame = card, stroke = stroke, status = status, line = line }
	end

	local toast = text(panel, "Toast", UDim2.new(0.9, 0, 0, 30), UDim2.new(0.5, 0, 1, -42), COLORS.text, Enum.Font.GothamMedium)
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.TextXAlignment = Enum.TextXAlignment.Center
	toast.BackgroundTransparency = 0.1
	toast.BackgroundColor3 = Color3.fromRGB(10, 12, 18)
	toast.Visible = false
	toast.ZIndex = 5
	corner(toast, 8)

	gui.Parent = playerGui
	self._maid:Give(gui)
	self._panel = panel
	self._researchLabel = researchLabel
	self._toast = toast
	self:_render()
end

return ResearchController.new()
