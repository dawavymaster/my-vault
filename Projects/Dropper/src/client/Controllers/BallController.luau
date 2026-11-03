--!strict
--[[
	BallController (StarterPlayerScripts.Controllers)
	Draws the balls the server announces (BallsSpawned) and the "+N" text when they are collected.
	Visual only: the server already decided each ball's value and credits it on its own clock.

	How a ball moves (all times are server time from workspace:GetServerTimeNow()):
	  spawnAt -> entryAt   falls from Dropper.DropPoint to Conveyor.BeltStart (eased)
	  entryAt -> arriveAt  slides from BeltStart to BeltEnd at the belt speed
	  arriveAt             returns to the pool; floating "+value" if it is our own plot

	Standards: System/Memory-Management (object pool with a hard cap, one RenderStepped loop,
	everything reset on reuse, Maid owns connections), System/Security-Standards (server payload
	shape-checked before use). References: LihFolk "Object Pooling" (pool on the client, reset on
	reuse), LihFolk "Collectible Pickup FX" (one shared loop, no per-item tweens).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local MAX_BALLS = 200 -- hard cap on live visual balls (drop extras rather than lag)
local MAX_POPUPS = 30
local PREWARM = 30 -- parts created up front
local RENDER_DISTANCE = 250 -- studs; other players' plots farther than this are not drawn
local POPUP_TIME = 0.9 -- seconds the "+N" text lives
local POPUP_RISE = 4 -- studs it floats up
local HIDDEN_CFRAME = CFrame.new(0, -10_000, 0) -- pooled parts wait here

-- Ball colour by value, so upgrades are visible at a glance.
local VALUE_COLORS: { { min: number, color: Color3 } } = {
	{ min = 1_000, color = Color3.fromRGB(255, 85, 255) },
	{ min = 100, color = Color3.fromRGB(255, 200, 40) },
	{ min = 10, color = Color3.fromRGB(80, 200, 255) },
	{ min = 0, color = Color3.fromRGB(120, 255, 120) },
}

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type PlotGeometry = { drop: Vector3, beltStart: Vector3, beltEnd: Vector3, mine: boolean }

type ActiveBall = {
	part: BasePart,
	geo: PlotGeometry,
	spawnAt: number,
	entryAt: number,
	arriveAt: number,
	value: number,
}

type Popup = { anchor: Attachment, label: TextLabel, origin: Vector3, bornAt: number }

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_folder: Folder?,
	_freeBalls: { BasePart },
	_active: { ActiveBall },
	_freePopups: { Popup },
	_popups: { Popup },
}

local BallController = {}
BallController.__index = BallController

export type BallController = typeof(setmetatable({} :: Fields, BallController))

function BallController.new(): BallController
	local self: Fields = {
		_maid = Maid.new(),
		_player = Players.LocalPlayer,
		_folder = nil,
		_freeBalls = {},
		_active = {},
		_freePopups = {},
		_popups = {},
	}
	return setmetatable(self, BallController)
end

--------------------------------------------------------------------------------
-- Pools
--------------------------------------------------------------------------------

local function newBallPart(): BasePart
	local part = Instance.new("Part")
	part.Name = "Ball"
	part.Shape = Enum.PartType.Ball
	part.Size = Vector3.one * 1.1
	part.Material = Enum.Material.Neon
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.CFrame = HIDDEN_CFRAME
	return part
end

function BallController._takeBall(self: BallController): BasePart?
	local pooled = table.remove(self._freeBalls)
	if pooled then
		return pooled
	end
	if #self._active >= MAX_BALLS then
		return nil -- at the cap: skip drawing this one (the server still pays for it)
	end
	local part = newBallPart()
	part.Parent = self._folder
	return part
end

function BallController._returnBall(self: BallController, part: BasePart)
	part.CFrame = HIDDEN_CFRAME -- reset on reuse: position is the only state we change
	table.insert(self._freeBalls, part)
end

function BallController._takePopup(self: BallController): Popup?
	local popup = table.remove(self._freePopups)
	if popup then
		return popup
	end
	if #self._popups >= MAX_POPUPS then
		return nil
	end
	local anchor = Instance.new("Attachment")
	anchor.Name = "PopupAnchor"
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromOffset(120, 40)
	gui.AlwaysOnTop = true
	gui.LightInfluence = 0
	gui.Adornee = anchor
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.FredokaOne
	label.TextScaled = true
	label.TextColor3 = Color3.fromRGB(255, 230, 80)
	label.TextStrokeTransparency = 0.2
	label.Parent = gui
	gui.Parent = anchor
	anchor.Parent = Workspace.Terrain -- attachments need a part parent; Terrain is always there
	self._maid:Give(anchor)
	return { anchor = anchor, label = label, origin = Vector3.zero, bornAt = 0 }
end

--------------------------------------------------------------------------------
-- Plot lookup (plots may stream in and out, so read positions when a ball spawns)
--------------------------------------------------------------------------------

function BallController._geometry(self: BallController, plotName: string): PlotGeometry?
	for _, model in CollectionService:GetTagged(Config.PLOT_TAG) do
		if model.Name == plotName then
			local dropper = model:FindFirstChild("Dropper")
			local drop = dropper and dropper:FindFirstChild("DropPoint", true)
			local conveyor = model:FindFirstChild("Conveyor")
			local a = conveyor and conveyor:FindFirstChild("BeltStart")
			local b = conveyor and conveyor:FindFirstChild("BeltEnd")
			if drop and drop:IsA("Attachment") and a and a:IsA("Attachment") and b and b:IsA("Attachment") then
				return {
					drop = drop.WorldPosition,
					beltStart = a.WorldPosition + Vector3.new(0, 0.55, 0), -- sit on top of the belt
					beltEnd = b.WorldPosition + Vector3.new(0, 0.55, 0),
					mine = model:GetAttribute("OwnerUserId") == self._player.UserId,
				}
			end
			return nil
		end
	end
	return nil
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function BallController.Init(self: BallController)
	local folder = Instance.new("Folder")
	folder.Name = "ClientBalls"
	folder.Parent = Workspace
	self._folder = self._maid:Give(folder)
	for _ = 1, PREWARM do
		local part = newBallPart()
		part.Parent = folder
		table.insert(self._freeBalls, part)
	end
end

function BallController.Start(self: BallController)
	local remote = Remotes.waitFor("BallsSpawned")
	if not (remote and remote:IsA("RemoteEvent")) then
		warn("[BallController] BallsSpawned remote not found")
		return
	end
	self._maid:Give(remote.OnClientEvent:Connect(function(batch: unknown)
		self:_onBatch(batch)
	end))
	self._maid:Give(RunService.RenderStepped:Connect(function()
		self:_render(Workspace:GetServerTimeNow())
	end))
end

function BallController.Destroy(self: BallController)
	table.clear(self._active)
	table.clear(self._freeBalls)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Incoming balls
--------------------------------------------------------------------------------

local function isFiniteNumber(v: unknown): boolean
	return typeof(v) == "number" and v == v and math.abs(v) ~= math.huge
end

function BallController._onBatch(self: BallController, batch: unknown)
	if typeof(batch) ~= "table" then
		return
	end
	local camera = Workspace.CurrentCamera
	local cameraPos = if camera then camera.CFrame.Position else Vector3.zero
	local geoCache: { [string]: PlotGeometry | false } = {}

	for _, raw in batch :: { unknown } do
		if typeof(raw) ~= "table" then
			continue
		end
		local b = raw :: { [string]: unknown }
		if
			typeof(b.plot) ~= "string"
			or not isFiniteNumber(b.spawnAt)
			or not isFiniteNumber(b.entryAt)
			or not isFiniteNumber(b.arriveAt)
			or not isFiniteNumber(b.value)
		then
			continue
		end
		local plotName = b.plot :: string
		local cached = geoCache[plotName]
		if cached == nil then
			local found = self:_geometry(plotName)
			cached = if found then found else false
			geoCache[plotName] = cached :: PlotGeometry | false
		end
		if not cached then
			continue -- plot not streamed in on this client
		end
		local geo = cached :: PlotGeometry
		if not geo.mine and (geo.beltStart - cameraPos).Magnitude > RENDER_DISTANCE then
			continue
		end

		local part = self:_takeBall()
		if part then
			local value = b.value :: number
			for _, tier in VALUE_COLORS do
				if value >= tier.min then
					part.Color = tier.color
					break
				end
			end
			table.insert(self._active, {
				part = part,
				geo = geo,
				spawnAt = b.spawnAt :: number,
				entryAt = b.entryAt :: number,
				arriveAt = b.arriveAt :: number,
				value = value,
			})
		end
	end
end

--------------------------------------------------------------------------------
-- Per-frame update
--------------------------------------------------------------------------------

function BallController._render(self: BallController, now: number)
	local active = self._active
	local i = 1
	while i <= #active do
		local ball = active[i]
		local geo = ball.geo
		if now >= ball.arriveAt then
			if geo.mine then
				self:_popup(geo.beltEnd, ball.value, now)
			end
			self:_returnBall(ball.part)
			active[i] = active[#active]
			active[#active] = nil
			continue
		elseif now < ball.spawnAt then
			ball.part.CFrame = HIDDEN_CFRAME -- scheduled for a moment from now
		elseif now < ball.entryAt then
			local t = (now - ball.spawnAt) / math.max(ball.entryAt - ball.spawnAt, 1e-3)
			ball.part.CFrame = CFrame.new(geo.drop:Lerp(geo.beltStart, t * t)) -- ease-in like gravity
		else
			local t = (now - ball.entryAt) / math.max(ball.arriveAt - ball.entryAt, 1e-3)
			ball.part.CFrame = CFrame.new(geo.beltStart:Lerp(geo.beltEnd, t))
		end
		i += 1
	end

	local popups = self._popups
	local j = 1
	while j <= #popups do
		local popup = popups[j]
		local age = (now - popup.bornAt) / POPUP_TIME
		if age >= 1 then
			popup.label.Visible = false
			table.insert(self._freePopups, popup)
			popups[j] = popups[#popups]
			popups[#popups] = nil
			continue
		end
		popup.anchor.WorldPosition = popup.origin + Vector3.new(0, POPUP_RISE * age, 0)
		popup.label.TextTransparency = age * age
		popup.label.TextStrokeTransparency = 0.2 + 0.8 * age * age
		j += 1
	end
end

function BallController._popup(self: BallController, at: Vector3, value: number, now: number)
	local popup = self:_takePopup()
	if not popup then
		return
	end
	popup.origin = at + Vector3.new(0, 1.5, 0)
	popup.bornAt = now
	popup.label.Text = `+{Config.formatNumber(value)}`
	popup.label.TextTransparency = 0
	popup.label.Visible = true
	popup.anchor.WorldPosition = popup.origin
	table.insert(self._popups, popup)
end

return BallController.new()
