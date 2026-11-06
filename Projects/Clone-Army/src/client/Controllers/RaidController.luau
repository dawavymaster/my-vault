--!strict
--[[
	RaidController (StarterPlayerScripts.Controllers)
	⚔ RAID button -> board of raid targets in this server (refreshed every BOARD_REFRESH s while
	open). Pick a target, a send share (25/50/75/90%) and the loot (coins / egg); the panel
	previews win chance and what you risk with RaidConfig, then sends the Raid intent. Shows the
	result, and a banner when someone raids you (RaidNotice).

	Display only: every number shown is recomputed and enforced by RaidService.
	Standards: System/Luau-Architecture, System/Security-Standards (intent only; payloads
	shape-checked), System/Memory-Management (_uiMaid screen, _listMaid per redraw, refresh thread
	in _maid).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Raid = require(ReplicatedStorage:WaitForChild("RaidConfig"))
local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local HudLayout = require(ReplicatedStorage:WaitForChild("HudLayout"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Responsive = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Responsive"))
local RailButton = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("RailButton"))
local Sfx = require(script.Parent.Parent:WaitForChild("Lib"):WaitForChild("Sfx"))

local BOARD_REFRESH = 3
local PERCENTS = { 0.25, 0.5, 0.75, 0.9 }
local ACCENT = Color3.fromRGB(220, 70, 70)
local DIM = Color3.fromRGB(70, 70, 85)

type Target = Remotes.RaidTarget

type Fields = {
	_maid: Maid.Maid,
	_uiMaid: Maid.Maid,
	_listMaid: Maid.Maid,
	_player: Player,
	_boardFn: RemoteFunction?,
	_raidFn: RemoteFunction?,
	_targets: { Target },
	_myClones: number,
	_myShield: number,
	_myCooldown: number,
	_selected: number?, -- target userId
	_percent: number,
	_loot: Raid.Loot,
	_busy: boolean,
	_panel: Frame?,
	_list: ScrollingFrame?,
	_header: TextLabel?,
	_preview: TextLabel?,
	_percentButtons: { TextButton },
	_lootButtons: { [string]: TextButton },
	_attack: TextButton?,
	_banner: TextLabel?,
}

local RaidController = {}
RaidController.__index = RaidController

export type RaidController = typeof(setmetatable({} :: Fields, RaidController))

function RaidController.new(): RaidController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_listMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_boardFn = nil,
		_raidFn = nil,
		_targets = {},
		_myClones = 0,
		_myShield = 0,
		_myCooldown = 0,
		_selected = nil,
		_percent = 0.5,
		_loot = "coins",
		_busy = false,
		_panel = nil,
		_list = nil,
		_header = nil,
		_preview = nil,
		_percentButtons = {},
		_lootButtons = {},
		_attack = nil,
		_banner = nil,
	}
	return setmetatable(self, RaidController)
end

function RaidController.Init(self: RaidController)
	self:_buildUi()
end

function RaidController.Start(self: RaidController)
	self._boardFn = Remotes.waitForFunction("GetRaidTargets")
	self._raidFn = Remotes.waitForFunction("Raid")
	local notice = Remotes.waitFor("RaidNotice")
	if notice then
		self._maid:Give(notice.OnClientEvent:Connect(function(payload: unknown)
			self:_onNotice(payload)
		end))
	end
	-- Refresh the board while the panel is open.
	self._maid:Give(task.spawn(function()
		while true do
			local panel = self._panel
			if panel and panel.Visible then
				self:_refresh()
			end
			task.wait(BOARD_REFRESH)
		end
	end))
end

function RaidController.Destroy(self: RaidController)
	self._listMaid:Clean()
	self._uiMaid:Clean()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Data
--------------------------------------------------------------------------------

local function validTarget(t: any): boolean
	return typeof(t) == "table"
		and typeof(t.userId) == "number"
		and typeof(t.name) == "string"
		and typeof(t.clones) == "number"
		and typeof(t.coins) == "number"
		and typeof(t.vaultEggs) == "number"
		and typeof(t.shieldLeft) == "number"
		and typeof(t.cooldownLeft) == "number"
		and typeof(t.bracket) == "string"
end

function RaidController._refresh(self: RaidController)
	local fn = self._boardFn
	if not fn then
		return
	end
	local ok, board = pcall(fn.InvokeServer, fn)
	if not ok or typeof(board) ~= "table" then
		return
	end
	local b = board :: any
	if typeof(b.targets) ~= "table" or typeof(b.clones) ~= "number" then
		return
	end
	local targets: { Target } = {}
	for _, t in b.targets do
		if validTarget(t) then
			table.insert(targets, t)
		end
	end
	self._targets = targets
	self._myClones = b.clones
	self._myShield = if typeof(b.shieldLeft) == "number" then b.shieldLeft else 0
	self._myCooldown = if typeof(b.cooldownLeft) == "number" then b.cooldownLeft else 0
	self:_renderList()
	self:_renderControls()
end

function RaidController._selectedTarget(self: RaidController): Target?
	for _, t in self._targets do
		if t.userId == self._selected then
			return t
		end
	end
	return nil
end

-- "" when raidable, otherwise the reason (mirrors RaidService's checks for display).
local function blockReason(t: Target, myCooldown: number): string
	if myCooldown > 0 then
		return `Cooldown {Raid.clock(myCooldown)}`
	end
	if t.shieldLeft > 0 then
		return `🛡 {Raid.clock(t.shieldLeft)}`
	end
	if t.cooldownLeft > 0 then
		return `Again in {Raid.clock(t.cooldownLeft)}`
	end
	if t.bracket == "weak" then
		return "Too weak"
	end
	if t.bracket == "strong" then
		return "Too strong"
	end
	return ""
end

--------------------------------------------------------------------------------
-- Actions
--------------------------------------------------------------------------------

function RaidController.Toggle(self: RaidController)
	local panel = self._panel
	if not panel then
		return
	end
	panel.Visible = not panel.Visible
	if panel.Visible then
		task.spawn(self._refresh, self)
	end
end

function RaidController._attackNow(self: RaidController)
	local fn, target = self._raidFn, self:_selectedTarget()
	if not fn or not target or self._busy then
		return
	end
	self._busy = true
	task.spawn(function()
		local ok, success, message = pcall(fn.InvokeServer, fn, target.userId, self._percent, self._loot)
		self._busy = false
		if ok and success == true then
			Sfx.play("raid")
		end
		if ok and typeof(message) == "string" then
			self:_showBanner(message, if success == true then Color3.fromRGB(255, 215, 60) else Color3.fromRGB(255, 120, 120))
		end
		self:_refresh()
	end)
end

function RaidController._onNotice(self: RaidController, payload: unknown)
	if typeof(payload) ~= "table" then
		return
	end
	local p = payload :: any
	if typeof(p.attacker) ~= "string" or typeof(p.won) ~= "boolean" then
		return
	end
	local text
	if p.won then
		local what = if typeof(p.eggZone) == "number" and Lane.ZONES[p.eggZone]
			then `a {Lane.ZONES[p.eggZone].name} Egg`
			else `💰 {Config.format(if typeof(p.coins) == "number" then p.coins else 0)}`
		text = `⚔ {p.attacker} raided you and stole {what}! 🛡 3:00`
	else
		text = `🛡 You fought off {p.attacker}'s raid!`
	end
	Sfx.play("raid")
	self:_showBanner(text, if p.won then Color3.fromRGB(255, 120, 120) else Color3.fromRGB(150, 255, 170))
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

local function textLabel(name: string, parent: Instance, text: string): TextLabel
	local l = Instance.new("TextLabel")
	l.Name = name
	l.BackgroundTransparency = 1
	l.Font = Enum.Font.FredokaOne
	l.TextScaled = true
	l.TextColor3 = Color3.new(1, 1, 1)
	l.TextStrokeTransparency = 0
	l.Text = text
	l.Parent = parent
	return l
end

function RaidController._buildUi(self: RaidController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "RaidUI"
	gui.ResetOnSpawn = false
	Responsive.attach(gui, self._uiMaid) -- scales the whole screen down on phones (UiConfig)
	gui.DisplayOrder = 4

	local open = textButton("RaidButton", gui, "⚔\nRAID", ACCENT)
	local slot = HudLayout.railSlot("Raid")
	open.AnchorPoint, open.Position, open.Size = slot.anchor, slot.pos, slot.size
	RailButton.decorate(open, HudLayout.ICONS.Raid, "RAID")
	self._uiMaid:Give(open.Activated:Connect(function()
		self:Toggle()
	end))

	local panel = Instance.new("Frame")
	panel.Name = "Panel"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromOffset(620, 460)
	panel.BackgroundColor3 = Color3.fromRGB(30, 30, 45)
	panel.Visible = false
	local pc = Instance.new("UICorner")
	pc.CornerRadius = UDim.new(0, 16)
	pc.Parent = panel
	panel.Parent = gui

	local header = textLabel("Header", panel, "Raid")
	header.Position = UDim2.fromOffset(16, 10)
	header.Size = UDim2.new(1, -80, 0, 34)
	header.TextXAlignment = Enum.TextXAlignment.Left
	local close = textButton("Close", panel, "X", Color3.fromRGB(200, 60, 60))
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -10, 0, 10)
	close.Size = UDim2.fromOffset(36, 36)
	self._uiMaid:Give(close.Activated:Connect(function()
		panel.Visible = false
	end))

	local list = Instance.new("ScrollingFrame")
	list.Name = "List"
	list.Position = UDim2.fromOffset(12, 54)
	list.Size = UDim2.new(1, -24, 0, 230)
	list.BackgroundTransparency = 1
	list.ScrollBarThickness = 8
	list.AutomaticCanvasSize = Enum.AutomaticSize.Y
	list.CanvasSize = UDim2.new()
	list.Parent = panel
	local layout = Instance.new("UIListLayout")
	layout.Padding = UDim.new(0, 6)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = list

	-- Controls: send share, loot, preview, attack.
	for i, pct in PERCENTS do
		local b = textButton(`Pct{math.floor(pct * 100)}`, panel, `{math.floor(pct * 100)}%`, DIM)
		b.Position = UDim2.fromOffset(12 + (i - 1) * 78, 296)
		b.Size = UDim2.fromOffset(72, 40)
		self._uiMaid:Give(b.Activated:Connect(function()
			self._percent = pct
			self:_renderControls()
		end))
		table.insert(self._percentButtons, b)
	end
	for i, loot in { "coins", "egg" } :: { Raid.Loot } do
		local b = textButton(`Loot_{loot}`, panel, if loot == "coins" then "💰 Coins" else "🥚 Egg", DIM)
		b.Position = UDim2.fromOffset(340 + (i - 1) * 134, 296)
		b.Size = UDim2.fromOffset(128, 40)
		self._uiMaid:Give(b.Activated:Connect(function()
			self._loot = loot
			self:_renderControls()
		end))
		self._lootButtons[loot] = b
	end
	local preview = textLabel("Preview", panel, "Pick a target")
	preview.Position = UDim2.fromOffset(12, 344)
	preview.Size = UDim2.new(1, -24, 0, 50)
	local attack = textButton("Attack", panel, "⚔ ATTACK", ACCENT)
	attack.AnchorPoint = Vector2.new(0.5, 1)
	attack.Position = UDim2.new(0.5, 0, 1, -12)
	attack.Size = UDim2.fromOffset(240, 50)
	self._uiMaid:Give(attack.Activated:Connect(function()
		self:_attackNow()
	end))

	local banner = textLabel("Banner", gui, "")
	banner.AnchorPoint = Vector2.new(0.5, 0)
	banner.Position = UDim2.fromScale(0.5, 0.17)
	banner.Size = UDim2.fromScale(0.7, 0.06)
	banner.TextTransparency = 1
	banner.TextStrokeTransparency = 1
	banner.ZIndex = 5

	gui.Parent = playerGui
	self._uiMaid:Give(gui)
	self._panel, self._list, self._header, self._preview, self._attack, self._banner = panel, list, header, preview, attack, banner
	self:_renderControls()
end

function RaidController._renderList(self: RaidController)
	local list, header = self._list, self._header
	if not (list and header) then
		return
	end
	local status = {}
	if self._myShield > 0 then
		table.insert(status, `🛡 {Raid.clock(self._myShield)} (attacking drops it)`)
	end
	if self._myCooldown > 0 then
		table.insert(status, `⏳ {Raid.clock(self._myCooldown)}`)
	end
	header.Text = `⚔ Raid · your army {Config.format(self._myClones)}` .. (if #status > 0 then "  " .. table.concat(status, " ") else "")

	self._listMaid:Clean()
	if #self._targets == 0 then
		local empty = textLabel("Empty", list, "No one else in this server yet")
		empty.Size = UDim2.new(1, -12, 0, 40)
		self._listMaid:Give(empty)
		return
	end
	for i, t in self._targets do
		local reason = blockReason(t, 0)
		local row = textButton(`T{t.userId}`, list, "", if t.userId == self._selected then Color3.fromRGB(90, 60, 60) else DIM)
		row.LayoutOrder = i
		row.Size = UDim2.new(1, -12, 0, 44)
		local name = textLabel("Name", row, `{t.name}`)
		name.Position = UDim2.fromOffset(10, 4)
		name.Size = UDim2.new(0.38, 0, 1, -8)
		name.TextXAlignment = Enum.TextXAlignment.Left
		local stats = textLabel("Stats", row, `💪 {Config.format(t.clones)}  💰 {Config.format(t.coins)}  🥚 {t.vaultEggs}`)
		stats.Position = UDim2.new(0.38, 0, 0, 4)
		stats.Size = UDim2.new(0.4, 0, 1, -8)
		local state = textLabel("State", row, if reason == "" then "Ready" else reason)
		state.Position = UDim2.new(0.78, 0, 0, 4)
		state.Size = UDim2.new(0.22, -8, 1, -8)
		state.TextColor3 = if reason == "" then Color3.fromRGB(150, 255, 170) else Color3.fromRGB(255, 160, 120)
		self._listMaid:Give(row)
		self._listMaid:Give(row.Activated:Connect(function()
			self._selected = t.userId
			self:_renderList()
			self:_renderControls()
		end))
	end
end

function RaidController._renderControls(self: RaidController)
	for _, b in self._percentButtons do
		b.BackgroundColor3 = if b.Name == `Pct{math.floor(self._percent * 100)}` then ACCENT else DIM
	end
	for loot, b in self._lootButtons do
		b.BackgroundColor3 = if loot == self._loot then ACCENT else DIM
	end
	local preview, attack = self._preview, self._attack
	if not (preview and attack) then
		return
	end
	local t = self:_selectedTarget()
	if not t then
		preview.Text = "Pick a target"
		attack.BackgroundColor3 = DIM
		return
	end
	local sent = Raid.attackPower(self._myClones, self._percent)
	local chance = Raid.winChance(sent, Raid.defensePower(t.clones))
	local reason = blockReason(t, self._myCooldown)
	if reason == "" and self._loot == "egg" and t.vaultEggs == 0 then
		reason = "No eggs to steal"
	end
	local gain = if self._loot == "egg"
		then "1 egg"
		else `💰 {Config.format(Raid.coinLoot(t.coins, Raid.isRaidingUp(self._myClones, t.clones)))}`
	preview.Text = `Send {Config.format(sent)} vs {Config.format(Raid.defensePower(t.clones))} defense · {math.floor(chance * 100)}% win`
		.. `\nWin: {gain}, lose {Config.format(Raid.casualties(sent, true))} · Fail: lose {Config.format(sent)}`
		.. (if reason ~= "" then `  ({reason})` else "")
	attack.BackgroundColor3 = if reason == "" then ACCENT else DIM
end

function RaidController._showBanner(self: RaidController, text: string, color: Color3)
	local banner = self._banner
	if not banner then
		return
	end
	banner.Text = text
	banner.TextColor3 = color
	banner.TextTransparency = 0
	banner.TextStrokeTransparency = 0
	TweenService:Create(banner, TweenInfo.new(0.8, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, 3), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	}):Play()
end

return RaidController.new()
