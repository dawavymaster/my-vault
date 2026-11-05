--!strict
--[[
	RebirthController (StarterPlayerScripts.Controllers)
	♻ REBIRTH button (green when the server's state says the gate is beaten, grey with the
	requirement otherwise), a confirm dialog listing what resets / what you keep / the new
	multiplier, and a white flash on success. Sends only the Rebirth intent.

	Standards: System/Luau-Architecture, System/Security-Standards (intent only; the button state
	is a hint, the server re-checks), System/Memory-Management (_uiMaid owns the screen).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local HudLayout = require(ReplicatedStorage:WaitForChild("HudLayout"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))
local RailButton = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("RailButton"))
local Sfx = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Sfx"))

local READY_COLOR = Color3.fromRGB(70, 200, 120)
local LOCKED_COLOR = Color3.fromRGB(110, 110, 120)

type Fields = {
	_maid: Maid.Maid,
	_uiMaid: Maid.Maid,
	_player: Player,
	_remote: RemoteFunction?,
	_zone: number,
	_rebirths: number,
	_clones: number,
	_busy: boolean,
	_button: TextButton?,
	_caption: TextLabel?, -- rail caption: REBIRTH / READY!
	_dialog: Frame?,
	_body: TextLabel?,
	_flash: Frame?,
	_toast: TextLabel?,
}

local RebirthController = {}
RebirthController.__index = RebirthController

export type RebirthController = typeof(setmetatable({} :: Fields, RebirthController))

function RebirthController.new(): RebirthController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_remote = nil,
		_zone = 1,
		_rebirths = 0,
		_clones = 0,
		_busy = false,
		_button = nil,
		_caption = nil,
		_dialog = nil,
		_body = nil,
		_flash = nil,
		_toast = nil,
	}
	return setmetatable(self, RebirthController)
end

function RebirthController.Init(self: RebirthController)
	self:_buildUi()
end

function RebirthController.Start(self: RebirthController)
	self._remote = Remotes.waitForFunction("Rebirth")
	local lane = Remotes.waitFor("LaneState")
	if lane then
		self._maid:Give(lane.OnClientEvent:Connect(function(payload: unknown)
			if typeof(payload) == "table" and typeof((payload :: any).zone) == "number" then
				self._zone = (payload :: any).zone
				self:_render()
			end
		end))
	end
	local clone = Remotes.waitFor("CloneState")
	if clone then
		self._maid:Give(clone.OnClientEvent:Connect(function(payload: unknown)
			if typeof(payload) == "table" and typeof((payload :: any).rebirths) == "number" then
				self._rebirths = (payload :: any).rebirths
				if typeof((payload :: any).clones) == "number" then
					self._clones = (payload :: any).clones
				end
				self:_render()
			end
		end))
	end

	-- Initial sync from the server's attributes (first pushes may predate these connections).
	local zone, rebirths, clones = self._player:GetAttribute("Zone"), self._player:GetAttribute("Rebirths"), self._player:GetAttribute("Clones")
	if typeof(clones) == "number" then
		self._clones = clones
	end
	if typeof(zone) == "number" then
		self._zone = zone
	end
	if typeof(rebirths) == "number" then
		self._rebirths = rebirths
	end
	self:_render()
end

function RebirthController.Destroy(self: RebirthController)
	self._uiMaid:Clean()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- State
--------------------------------------------------------------------------------

function RebirthController._render(self: RebirthController)
	local button = self._button
	if not button then
		return
	end
	button.BackgroundColor3 = if Lane.canRebirth(self._zone, self._rebirths, self._clones) then READY_COLOR else LOCKED_COLOR
	-- Rail button is a 72 px square: short label only. Locked taps toast the full _status().
	local caption = self._caption
	if caption then
		caption.Text = if Lane.canRebirth(self._zone, self._rebirths, self._clones) then "READY!" else "REBIRTH"
	end
end

-- Button label: ready, the boss still to beat, or the endgame ascension clone cost.
function RebirthController._status(self: RebirthController): string
	if self._zone <= Lane.rebirthZone(self._rebirths) then
		return `♻ Beat {Lane.ZONES[Lane.rebirthZone(self._rebirths)].name} boss`
	end
	if not Lane.canRebirth(self._zone, self._rebirths, self._clones) then
		return `♻ Ascend: {Config.format(Lane.rebirthCloneCost(self._rebirths))} clones`
	end
	return `♻ REBIRTH ({self._rebirths})`
end

function RebirthController._openDialog(self: RebirthController)
	local dialog, body = self._dialog, self._body
	if not (dialog and body) then
		return
	end
	if not Lane.canRebirth(self._zone, self._rebirths, self._clones) then
		self:_showToast((string.gsub(self:_status(), "^♻ ", "")))
		return
	end
	local nextCount = self._rebirths + 1
	local lines = {
		`Rebirth #{nextCount}`,
		`Spawn x{Config.formatRate(Config.rebirthMultiplier(self._rebirths))} → x{Config.formatRate(Config.rebirthMultiplier(nextCount))}`,
		"Resets: clones, coins, lane progress",
		"Keeps: all pets",
	}
	if Pet.equipSlots(nextCount) > Pet.equipSlots(self._rebirths) then
		table.insert(lines, `+1 pet slot ({Pet.equipSlots(nextCount)} total)`)
	end
	local skin = Config.skinFor(nextCount)
	if skin and skin.minRebirths == nextCount then
		table.insert(lines, `Unlocks {skin.name} clone skin!`)
	end
	body.Text = table.concat(lines, "\n")
	dialog.Visible = true
end

function RebirthController._confirm(self: RebirthController)
	local remote, dialog = self._remote, self._dialog
	if dialog then
		dialog.Visible = false
	end
	if not remote or self._busy then
		return
	end
	self._busy = true
	task.spawn(function()
		local ok, success, message = pcall(remote.InvokeServer, remote)
		self._busy = false
		if not ok then
			self:_showToast("Rebirth failed, try again")
			return
		end
		if typeof(message) == "string" then
			self:_showToast(message)
		end
		if success == true then
			Sfx.play("rebirth")
			self:_flashScreen()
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
	c.CornerRadius = UDim.new(0, 10)
	c.Parent = b
	b.Parent = parent
	return b
end

function RebirthController._buildUi(self: RebirthController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "RebirthUI"
	gui.ResetOnSpawn = false
	Responsive.attach(gui, self._uiMaid) -- scales the whole screen down on phones (UiConfig)
	gui.DisplayOrder = 5

	local button = textButton("RebirthButton", gui, "♻\nREBIRTH", LOCKED_COLOR)
	local slot = HudLayout.railSlot("Rebirth")
	button.AnchorPoint, button.Position, button.Size = slot.anchor, slot.pos, slot.size
	self._caption = RailButton.decorate(button, HudLayout.ICONS.Rebirth, "REBIRTH")
	self._uiMaid:Give(button.Activated:Connect(function()
		self:_openDialog()
	end))

	local dialog = Instance.new("Frame")
	dialog.Name = "Confirm"
	dialog.AnchorPoint = Vector2.new(0.5, 0.5)
	dialog.Position = UDim2.fromScale(0.5, 0.5)
	dialog.Size = UDim2.fromOffset(420, 300)
	dialog.BackgroundColor3 = Color3.fromRGB(30, 30, 45)
	dialog.Visible = false
	local dc = Instance.new("UICorner")
	dc.CornerRadius = UDim.new(0, 16)
	dc.Parent = dialog
	dialog.Parent = gui

	local body = Instance.new("TextLabel")
	body.Name = "Body"
	body.BackgroundTransparency = 1
	body.Position = UDim2.fromOffset(20, 16)
	body.Size = UDim2.new(1, -40, 1, -96)
	body.Font = Enum.Font.FredokaOne
	body.TextScaled = true
	body.TextColor3 = Color3.new(1, 1, 1)
	body.TextStrokeTransparency = 0.5
	body.Text = ""
	body.Parent = dialog

	local yes = textButton("Yes", dialog, "REBIRTH", READY_COLOR)
	yes.AnchorPoint = Vector2.new(0, 1)
	yes.Position = UDim2.new(0, 20, 1, -16)
	yes.Size = UDim2.new(0.5, -30, 0, 56)
	self._uiMaid:Give(yes.Activated:Connect(function()
		self:_confirm()
	end))
	local no = textButton("No", dialog, "Cancel", Color3.fromRGB(200, 60, 60))
	no.AnchorPoint = Vector2.new(1, 1)
	no.Position = UDim2.new(1, -20, 1, -16)
	no.Size = UDim2.new(0.5, -30, 0, 56)
	self._uiMaid:Give(no.Activated:Connect(function()
		dialog.Visible = false
	end))

	local flash = Instance.new("Frame")
	flash.Name = "Flash"
	flash.Size = UDim2.fromScale(1, 1)
	flash.BackgroundColor3 = Color3.new(1, 1, 1)
	flash.BackgroundTransparency = 1
	flash.ZIndex = 10
	flash.Parent = gui

	local toast = Instance.new("TextLabel")
	toast.Name = "Toast"
	toast.BackgroundTransparency = 1
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.fromScale(0.5, 0.72)
	toast.Size = UDim2.fromScale(0.6, 0.06)
	toast.Font = Enum.Font.FredokaOne
	toast.TextScaled = true
	toast.TextColor3 = Color3.fromRGB(150, 255, 170)
	toast.TextStrokeTransparency = 1
	toast.TextTransparency = 1
	toast.ZIndex = 11
	toast.Parent = gui

	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._button, self._dialog, self._body, self._flash, self._toast = button, dialog, body, flash, toast
end

function RebirthController._flashScreen(self: RebirthController)
	local flash = self._flash
	if not flash then
		return
	end
	flash.BackgroundTransparency = 0
	TweenService:Create(flash, TweenInfo.new(1.2, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { BackgroundTransparency = 1 }):Play()
end

function RebirthController._showToast(self: RebirthController, message: string)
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

return RebirthController.new()
