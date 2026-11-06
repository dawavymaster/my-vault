--!strict
--[[
	RebirthController (StarterPlayerScripts.Controllers)
	Rebirth button + confirm dialog, built in code:
	  RebirthUI (ScreenGui)
	    RebirthButton (TextButton)  bottom left, above RESEARCH; only while the "CanRebirth" attribute is true
	    Dialog (Frame)              cost, bonus now -> next, what resets / what is kept, Confirm + Cancel

	A rebirth wipes the run, so it always takes two clicks (button, then Confirm). The dialog numbers
	are display copies (leaderstats + the Rebirths attribute + shared DropperConfig math); the server
	re-checks everything in RebirthService and its reply message is shown as-is.

	Standards: System/Security-Standards (intent only, no values sent), System/Memory-Management
	(Maid owns the ScreenGui and connections), System/Tech-Stack §4 (buttons work for mouse, touch, gamepad).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local TOAST_TIME = 3

local COLORS = {
	panel = Color3.fromRGB(26, 20, 40),
	text = Color3.fromRGB(240, 240, 245),
	muted = Color3.fromRGB(170, 165, 195),
	nova = Color3.fromRGB(190, 70, 255),
	confirm = Color3.fromRGB(190, 70, 255),
	cannot = Color3.fromRGB(90, 92, 105),
	cancel = Color3.fromRGB(60, 62, 75),
}

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_remote: RemoteFunction?,
	_button: TextButton?,
	_dialog: Frame?,
	_body: TextLabel?,
	_confirm: TextButton?,
	_toast: TextLabel?,
	_pending: boolean,
	_toastToken: number,
}

local RebirthController = {}
RebirthController.__index = RebirthController

export type RebirthController = typeof(setmetatable({} :: Fields, RebirthController))

function RebirthController.new(): RebirthController
	local self: Fields = {
		_maid = Maid.new(),
		_player = Players.LocalPlayer,
		_remote = nil,
		_button = nil,
		_dialog = nil,
		_body = nil,
		_confirm = nil,
		_toast = nil,
		_pending = false,
		_toastToken = 0,
	}
	return setmetatable(self, RebirthController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function RebirthController.Init(_self: RebirthController) end

function RebirthController.Start(self: RebirthController)
	self:_buildUi()

	local remote = Remotes.waitFor("Rebirth")
	if remote and remote:IsA("RemoteFunction") then
		self._remote = remote
	else
		warn("[RebirthController] Rebirth remote not found")
	end

	self._maid:Give(self._player.AttributeChanged:Connect(function(name: string)
		if name == "CanRebirth" or name == "Rebirths" then
			self:_render()
		end
	end))
	local leaderstats = self._player:WaitForChild("leaderstats")
	local currency = leaderstats:WaitForChild("Currency") :: NumberValue
	self._maid:Give(currency.Changed:Connect(function()
		local dialog = self._dialog
		if dialog and dialog.Visible then
			self:_render() -- keep "you have" live while the dialog is open
		end
	end))
	self:_render()
end

function RebirthController.Destroy(self: RebirthController)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Rendering (display copies only)
--------------------------------------------------------------------------------

function RebirthController._read(self: RebirthController): (number, number)
	local leaderstats = self._player:FindFirstChild("leaderstats")
	local currencyValue = leaderstats and leaderstats:FindFirstChild("Currency")
	local currency = if currencyValue and currencyValue:IsA("NumberValue") then currencyValue.Value else 0
	local rebirths = self._player:GetAttribute("Rebirths")
	return currency, if typeof(rebirths) == "number" then rebirths else 0
end

function RebirthController._render(self: RebirthController)
	local button, dialog, body, confirm = self._button, self._dialog, self._body, self._confirm
	if not (button and dialog and body and confirm) then
		return
	end
	local unlocked = self._player:GetAttribute("CanRebirth") == true
	button.Visible = unlocked
	if not unlocked then
		dialog.Visible = false
		return
	end

	local currency, rebirths = self:_read()
	local cost = Config.rebirthCost(rebirths)
	local now, nxt = Config.rebirthMultiplier(rebirths), Config.rebirthMultiplier(rebirths + 1)
	body.Text = table.concat({
		`Rebirth #{rebirths + 1}`,
		`Cost: $ {Config.formatNumber(cost)}  (you have $ {Config.formatNumber(currency)})`,
		`Ore value: x{now} -> x{nxt} forever`,
		"Resets: Currency and all $ upgrades (Combiner Forge too)",
		"Keeps: Research Data, research upgrades, tech tree",
	}, "\n")
	local affordable = currency >= cost
	confirm.BackgroundColor3 = if affordable then COLORS.confirm else COLORS.cannot
	confirm.Text = if affordable then "REBIRTH" else "NOT ENOUGH $"
end

function RebirthController._showToast(self: RebirthController, text: string)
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

function RebirthController._requestRebirth(self: RebirthController)
	local remote = self._remote
	if not remote or self._pending then
		return
	end
	self._pending = true
	task.spawn(function()
		local ok, success, message = pcall(remote.InvokeServer, remote)
		self._pending = false
		if not ok then
			self:_showToast("Rebirth failed, try again")
			return
		end
		self:_showToast(if typeof(message) == "string" then message else "")
		if success == true and self._dialog then
			self._dialog.Visible = false
		end
		self:_render()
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

local function button(parent: Instance, name: string, text: string, color: Color3): TextButton
	local b = Instance.new("TextButton")
	b.Name = name
	b.Text = text
	b.BackgroundColor3 = color
	b.Font = Enum.Font.FredokaOne
	b.TextScaled = true
	b.TextColor3 = COLORS.text
	corner(b, 10)
	b.Parent = parent
	return b
end

function RebirthController._buildUi(self: RebirthController)
	local playerGui = self._player:WaitForChild("PlayerGui")

	local gui = Instance.new("ScreenGui")
	gui.Name = "RebirthUI"
	gui.ResetOnSpawn = false
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	gui.DisplayOrder = 2 -- dialog above the shop / research panels

	-- Above RESEARCH (y -80) and SHOP (y -16), same 120 x 52 size.
	local open = button(gui, "RebirthButton", "REBIRTH", COLORS.nova)
	open.AnchorPoint = Vector2.new(0, 1)
	open.Position = UDim2.new(0, 16, 1, -144)
	open.Size = UDim2.fromOffset(120, 52)
	open.Visible = false

	local dialog = Instance.new("Frame")
	dialog.Name = "Dialog"
	dialog.AnchorPoint = Vector2.new(0.5, 0.5)
	dialog.Position = UDim2.fromScale(0.5, 0.5)
	dialog.Size = UDim2.new(0.9, 0, 0, 230)
	dialog.BackgroundColor3 = COLORS.panel
	dialog.Visible = false
	corner(dialog, 16)
	local stroke = Instance.new("UIStroke")
	stroke.Color = COLORS.nova
	stroke.Thickness = 2
	stroke.Parent = dialog
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(460, 230)
	limit.Parent = dialog
	dialog.Parent = gui

	local title = Instance.new("TextLabel")
	title.Name = "Title"
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(16, 12)
	title.Size = UDim2.new(1, -32, 0, 34)
	title.Font = Enum.Font.FredokaOne
	title.TextScaled = true
	title.TextColor3 = COLORS.nova
	title.Text = "SUPERNOVA REBIRTH"
	title.Parent = dialog

	local body = Instance.new("TextLabel")
	body.Name = "Body"
	body.BackgroundTransparency = 1
	body.Position = UDim2.fromOffset(16, 54)
	body.Size = UDim2.new(1, -32, 0, 100)
	body.Font = Enum.Font.GothamMedium
	body.TextSize = 16
	body.TextWrapped = true
	body.TextXAlignment = Enum.TextXAlignment.Left
	body.TextYAlignment = Enum.TextYAlignment.Top
	body.TextColor3 = COLORS.text
	body.Parent = dialog

	local confirm = button(dialog, "Confirm", "REBIRTH", COLORS.confirm)
	confirm.AnchorPoint = Vector2.new(1, 1)
	confirm.Position = UDim2.new(1, -16, 1, -16)
	confirm.Size = UDim2.new(0.5, -24, 0, 52)
	local cancel = button(dialog, "Cancel", "CANCEL", COLORS.cancel)
	cancel.AnchorPoint = Vector2.new(0, 1)
	cancel.Position = UDim2.new(0, 16, 1, -16)
	cancel.Size = UDim2.new(0.5, -24, 0, 52)

	local toast = Instance.new("TextLabel")
	toast.Name = "Toast"
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.new(0.5, 0, 0, 108)
	toast.Size = UDim2.fromOffset(420, 32)
	toast.BackgroundColor3 = COLORS.panel
	toast.BackgroundTransparency = 0.1
	toast.Font = Enum.Font.GothamMedium
	toast.TextScaled = true
	toast.TextColor3 = COLORS.text
	toast.Visible = false
	corner(toast, 8)
	local toastLimit = Instance.new("UISizeConstraint")
	toastLimit.MaxSize = Vector2.new(420, 32)
	toastLimit.Parent = toast
	toast.Size = UDim2.new(0.9, 0, 0, 32)
	toast.Parent = gui

	self._maid:Give(open.Activated:Connect(function()
		dialog.Visible = not dialog.Visible
		self:_render()
	end))
	self._maid:Give(cancel.Activated:Connect(function()
		dialog.Visible = false
	end))
	self._maid:Give(confirm.Activated:Connect(function()
		self:_requestRebirth()
	end))

	gui.Parent = playerGui
	self._maid:Give(gui)
	self._button = open
	self._dialog = dialog
	self._body = body
	self._confirm = confirm
	self._toast = toast
end

return RebirthController.new()
