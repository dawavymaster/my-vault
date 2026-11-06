--!strict
--[[
	BallController (StarterPlayerScripts.Controllers)
	Draws the balls the server announces (BallsSpawned), the ores the Splitter sends down Path A / B
	(OreRouted) and the "+N" text when they are delivered.
	Visual only: the server already decided each ore's tier, path and reward and pays it on its own clock.

	Overcharge Laser support: belt balls carry the server's DropID as an ATTRIBUTE on the pooled part
	(LaserController reads it from a raycast hit). Attribute, not a StringValue: no extra instance per
	ball, readable in one call from the hit part, and cleared on return to the pool. Balls are
	CanQuery = true so raycasts can hit them (still no collisions, touches or shadows).
	OreOvercharged(dropId) makes that ball Neon + steam (idempotent: the "Overcharged" attribute guards
	it; every pooled ball owns one disabled ParticleEmitter, so nothing is ever created twice).

	How a ball moves (all times are server time from workspace:GetServerTimeNow()):
	  spawnAt -> landAt    falls from its drill slot's DropPoint to where it lands (eased);
	                       landAt = spawnAt + FALL_TIME. Slot 1 lands on BeltStart; slots 2-4 on their rail
	  landAt -> entryAt    slides along the slot's side rail to BeltStart (zero time for slot 1)
	  entryAt -> arriveAt  slides from BeltStart to BeltEnd at the belt speed
	  arriveAt             returns to the pool (it entered the forge / splitter)
	How a routed ore moves (OreRouted):
	  startAt -> deliverAt  BeltEnd -> Splitter (CollectZone) -> CargoPod (A) or ResearchTerminal (B),
	                        coloured and sized by tier; "+N" (A) or "+N RD" (B) on our own plot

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
local CREDIT_COLOR = Color3.fromRGB(255, 230, 80)
local OVERCHARGED_COLOR = Color3.fromRGB(255, 170, 60)
local RESEARCH_COLOR = Color3.fromRGB(90, 220, 255)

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

-- One drill slot: where ores leave (DropPoint) and where they land (rail start, or BeltStart for slot 1).
type SlotGeometry = { drop: Vector3, land: Vector3 }

type PlotGeometry = {
	slots: { [number]: SlotGeometry },
	beltStart: Vector3,
	beltEnd: Vector3,
	splitter: Vector3, -- CollectZone top (falls back to beltEnd)
	dockA: Vector3, -- CargoPod (falls back to splitter)
	dockB: Vector3, -- ResearchTerminal (falls back to splitter)
	mine: boolean,
}

-- kind "drop": spawnAt/entryAt/arriveAt as above. kind "route": spawnAt = startAt, arriveAt = deliverAt,
-- `dock` is the path end, `amount`/`research` drive the popup.
type ActiveBall = {
	kind: "drop" | "route",
	part: BasePart,
	geo: PlotGeometry,
	spawnAt: number,
	entryAt: number,
	arriveAt: number,
	dock: Vector3,
	amount: number,
	research: boolean,
	from: Vector3, -- "drop": slot DropPoint
	land: Vector3, -- "drop": rail start (or BeltStart)
	dropId: string?, -- "drop": server DropID (laser target), nil for routed ores
}

local BALL_SIZE = 1.1
local TIER_SIZE_STEP = 0.15 -- +15% size per ore tier
local SPLIT_SHARE = 0.25 -- share of the route time spent reaching the splitter

type Popup = { anchor: Attachment, label: TextLabel, origin: Vector3, bornAt: number }

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_folder: Folder?,
	_freeBalls: { BasePart },
	_active: { ActiveBall },
	_freePopups: { Popup },
	_byDropId: { [string]: BasePart }, -- live belt balls by DropID (overcharge lookups)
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
		_byDropId = {},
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
	part.Material = Enum.Material.Metal -- belt ores look like ore; Neon is reserved for overcharged / routed
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = true -- the laser raycast must hit belt balls
	part.CanTouch = false
	part.CastShadow = false
	part.CFrame = HIDDEN_CFRAME
	local steam = Instance.new("ParticleEmitter") -- one per pooled ball, toggled; never re-created
	steam.Name = "Steam"
	steam.Enabled = false
	steam.Rate = 8
	steam.Lifetime = NumberRange.new(0.4, 0.7)
	steam.Speed = NumberRange.new(2, 4)
	steam.SpreadAngle = Vector2.new(25, 25)
	steam.Size = NumberSequence.new(0.35, 0)
	steam.Transparency = NumberSequence.new(0.3, 1)
	steam.Color = ColorSequence.new(Color3.fromRGB(255, 240, 220))
	steam.LightEmission = 0.4
	steam.Parent = part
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

function BallController._returnBall(self: BallController, part: BasePart, dropId: string?)
	part.CFrame = HIDDEN_CFRAME -- reset on reuse: position, colour and size are set again on take
	part.Size = Vector3.one * BALL_SIZE
	if dropId then
		self._byDropId[dropId] = nil
	end
	part:SetAttribute("DropID", nil)
	part:SetAttribute("Overcharged", nil)
	local steam = part:FindFirstChild("Steam")
	if steam and steam:IsA("ParticleEmitter") then
		steam.Enabled = false
		steam:Clear()
	end
	table.insert(self._freeBalls, part)
end

-- Server says an ore reached max heat. Idempotent; unknown / already-gone ids are ignored.
function BallController._onOvercharged(self: BallController, dropId: unknown)
	if typeof(dropId) ~= "string" then
		return
	end
	local part = self._byDropId[dropId]
	if not part or part:GetAttribute("Overcharged") then
		return
	end
	part:SetAttribute("Overcharged", true)
	part.Material = Enum.Material.Neon
	part.Color = OVERCHARGED_COLOR
	local steam = part:FindFirstChild("Steam")
	if steam and steam:IsA("ParticleEmitter") then
		steam.Enabled = true
	end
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
			local conveyor = model:FindFirstChild("Conveyor")
			local a = conveyor and conveyor:FindFirstChild("BeltStart")
			local b = conveyor and conveyor:FindFirstChild("BeltEnd")
			if a and a:IsA("Attachment") and b and b:IsA("Attachment") then
				local lift = Vector3.new(0, 0.55, 0) -- sit on top of the belt / rail
				local beltStart = a.WorldPosition + lift
				local beltEnd = b.WorldPosition + lift
				-- Drill slots (DrillSlots > DrillSlot_<i>), legacy Dropper as slot 1.
				local slots: { [number]: SlotGeometry } = {}
				local folder = model:FindFirstChild("DrillSlots")
				for i = 1, Config.MAX_DRILL_SLOTS do
					local slot = folder and folder:FindFirstChild(`DrillSlot_{i}`)
					local drop = slot and slot:FindFirstChild("DropPoint", true)
					if slot and drop and drop:IsA("Attachment") then
						local rail = slot:FindFirstChild("Rail")
						local railStart = rail and rail:FindFirstChild("RailStart")
						slots[i] = {
							drop = drop.WorldPosition,
							land = if railStart and railStart:IsA("Attachment") then railStart.WorldPosition + lift else beltStart,
						}
					end
				end
				if not slots[1] then
					local dropper = model:FindFirstChild("Dropper")
					local drop = dropper and dropper:FindFirstChild("DropPoint", true)
					if drop and drop:IsA("Attachment") then
						slots[1] = { drop = drop.WorldPosition, land = beltStart }
					end
				end
				local function top(name: string, fallback: Vector3): Vector3
					local p = model:FindFirstChild(name)
					return if p and p:IsA("BasePart") then p.Position + Vector3.new(0, p.Size.Y / 2 + 0.6, 0) else fallback
				end
				local splitter = top("CollectZone", beltEnd)
				return {
					slots = slots,
					beltStart = beltStart,
					beltEnd = beltEnd,
					splitter = splitter,
					dockA = top("CargoPod", splitter),
					dockB = top("ResearchTerminal", splitter),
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
	task.spawn(function() -- may yield; balls already draw meanwhile
		local routed = Remotes.waitFor("OreRouted")
		if routed and routed:IsA("RemoteEvent") then
			self._maid:Give(routed.OnClientEvent:Connect(function(batch: unknown)
				self:_onRouted(batch)
			end))
		else
			warn("[BallController] OreRouted remote not found")
		end
		local overcharged = Remotes.waitFor("OreOvercharged")
		if overcharged and overcharged:IsA("RemoteEvent") then
			self._maid:Give(overcharged.OnClientEvent:Connect(function(dropId: unknown)
				self:_onOvercharged(dropId)
			end))
		end
	end)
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
			or not Config.isDrillSlotIndex(b.slot)
			or typeof(b.id) ~= "string"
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
		local slotGeo = geo.slots[b.slot :: number]
		if not slotGeo then
			continue
		end

		local part = self:_takeBall()
		if part then
			local value = b.value :: number
			local dropId = b.id :: string
			part.Material = Enum.Material.Metal
			part:SetAttribute("DropID", dropId)
			self._byDropId[dropId] = part
			for _, tier in VALUE_COLORS do
				if value >= tier.min then
					part.Color = tier.color
					break
				end
			end
			table.insert(self._active, {
				kind = "drop",
				part = part,
				geo = geo,
				spawnAt = b.spawnAt :: number,
				entryAt = b.entryAt :: number,
				arriveAt = b.arriveAt :: number,
				dock = geo.beltEnd,
				amount = value,
				research = false,
				from = slotGeo.drop,
				land = slotGeo.land,
				dropId = dropId,
			})
		end
	end
end

function BallController._onRouted(self: BallController, batch: unknown)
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
		local r = raw :: { [string]: unknown }
		if
			typeof(r.plot) ~= "string"
			or not Config.isOreTier(r.tier)
			or (r.path ~= "A" and r.path ~= "B")
			or not isFiniteNumber(r.amount)
			or not isFiniteNumber(r.startAt)
			or not isFiniteNumber(r.deliverAt)
		then
			continue
		end
		local plotName = r.plot :: string
		local cached = geoCache[plotName]
		if cached == nil then
			local found = self:_geometry(plotName)
			cached = if found then found else false
			geoCache[plotName] = cached :: PlotGeometry | false
		end
		if not cached then
			continue
		end
		local geo = cached :: PlotGeometry
		if not geo.mine and (geo.splitter - cameraPos).Magnitude > RENDER_DISTANCE then
			continue
		end

		local part = self:_takeBall()
		if part then
			local tier = r.tier :: number
			local research = r.path == "B"
			part.Color = Config.getOreTier(tier).color
			part.Material = Enum.Material.Neon
			part.Size = Vector3.one * BALL_SIZE * (1 + TIER_SIZE_STEP * (tier - 1))
			local startAt = r.startAt :: number
			table.insert(self._active, {
				kind = "route",
				part = part,
				geo = geo,
				spawnAt = startAt,
				entryAt = startAt,
				arriveAt = r.deliverAt :: number,
				dock = if research then geo.dockB else geo.dockA,
				amount = r.amount :: number,
				research = research,
				from = geo.beltEnd,
				land = geo.beltEnd,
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
			if ball.kind == "route" and geo.mine then
				if ball.research then
					self:_popup(ball.dock, `+{Config.formatNumber(ball.amount)} RD`, RESEARCH_COLOR, now)
				else
					self:_popup(ball.dock, `+{Config.formatNumber(ball.amount)}`, CREDIT_COLOR, now)
				end
			end
			self:_returnBall(ball.part, ball.dropId)
			active[i] = active[#active]
			active[#active] = nil
			continue
		elseif now < ball.spawnAt then
			ball.part.CFrame = HIDDEN_CFRAME -- scheduled for a moment from now
		elseif ball.kind == "route" then
			-- Belt end -> splitter -> dock, piecewise linear.
			local t = (now - ball.spawnAt) / math.max(ball.arriveAt - ball.spawnAt, 1e-3)
			local pos = if t < SPLIT_SHARE
				then geo.beltEnd:Lerp(geo.splitter, t / SPLIT_SHARE)
				else geo.splitter:Lerp(ball.dock, (t - SPLIT_SHARE) / (1 - SPLIT_SHARE))
			ball.part.CFrame = CFrame.new(pos)
		elseif now < ball.spawnAt + Config.FALL_TIME and now < ball.entryAt then
			local t = (now - ball.spawnAt) / Config.FALL_TIME
			ball.part.CFrame = CFrame.new(ball.from:Lerp(ball.land, t * t)) -- ease-in like gravity
		elseif now < ball.entryAt then
			-- On the side rail: slide from where it landed to BeltStart.
			local landAt = ball.spawnAt + Config.FALL_TIME
			local t = (now - landAt) / math.max(ball.entryAt - landAt, 1e-3)
			ball.part.CFrame = CFrame.new(ball.land:Lerp(geo.beltStart, t))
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

function BallController._popup(self: BallController, at: Vector3, text: string, color: Color3, now: number)
	local popup = self:_takePopup()
	if not popup then
		return
	end
	popup.origin = at + Vector3.new(0, 1.5, 0)
	popup.bornAt = now
	popup.label.Text = text
	popup.label.TextColor3 = color
	popup.label.TextTransparency = 0
	popup.label.Visible = true
	popup.anchor.WorldPosition = popup.origin
	table.insert(self._popups, popup)
end

return BallController.new()
