--!strict
--[[
	RaidFxController (StarterPlayerScripts.Controllers)
	Raid cinematic, played by every nearby client when RaidService broadcasts RaidFx:
	glowing clone silhouettes charge in hopping arcs from the attacker to the defender (or to a
	point ahead of the attacker for the Studio training dummy), then a burst + "VICTORY!" (gold)
	or "DEFENDED!" (red). Purely visual; the outcome was already decided on the server.

	Standards: System/Luau-Architecture, System/Security-Standards (payload shape-checked and
	clamped), System/Memory-Management (each cinematic's parts live in one folder destroyed by a
	single task.delay), Engineering-Rules §21 (≤ MAX_GHOSTS parts × 2, distance-gated).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local MIN_GHOSTS, MAX_GHOSTS = 6, 16
local CHARGE_TIME = 1.2
local STAGGER = 0.05
local HOP = 4
local VIEW_DISTANCE = 300 -- skip cinematics this far from the camera
local DUMMY_DISTANCE = 40 -- studs ahead of the attacker when the target has no character
local WIN_COLOR = Color3.fromRGB(255, 210, 60)
local LOSS_COLOR = Color3.fromRGB(255, 80, 80)
local GHOST_COLOR = Color3.fromRGB(150, 220, 255)

type Fields = {
	_maid: Maid.Maid,
}

local RaidFxController = {}
RaidFxController.__index = RaidFxController

export type RaidFxController = typeof(setmetatable({} :: Fields, RaidFxController))

function RaidFxController.new(): RaidFxController
	local self: Fields = { _maid = Maid.new() }
	return setmetatable(self, RaidFxController)
end

function RaidFxController.Init(_self: RaidFxController) end

function RaidFxController.Start(self: RaidFxController)
	local fx = Remotes.waitFor("RaidFx")
	if not fx then
		return
	end
	self._maid:Give(fx.OnClientEvent:Connect(function(payload: unknown)
		if typeof(payload) ~= "table" then
			return
		end
		local p = payload :: any
		if typeof(p.attacker) ~= "number" or typeof(p.target) ~= "number" or typeof(p.won) ~= "boolean" or typeof(p.sent) ~= "number" then
			return
		end
		self:_play(p.attacker, p.target, p.won, p.sent)
	end))
end

function RaidFxController.Destroy(self: RaidFxController)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Cinematic
--------------------------------------------------------------------------------

local function rootOf(userId: number): BasePart?
	local player = Players:GetPlayerByUserId(userId)
	local character = player and player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root else nil
end

-- 6..16 ghosts, growing with log10 of the clones sent.
function RaidFxController.ghostCount(sent: number): number
	local n = MIN_GHOSTS + math.floor(math.log10(math.max(1, sent)) * 2)
	return math.clamp(n, MIN_GHOSTS, MAX_GHOSTS)
end

local function part(shape: Enum.PartType, size: Vector3, color: Color3, parent: Instance): Part
	local p = Instance.new("Part")
	p.Shape = shape
	p.Size = size
	p.Color = color
	p.Material = Enum.Material.Neon
	p.Transparency = 0.25
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Parent = parent
	return p
end

function RaidFxController._play(_self: RaidFxController, attackerId: number, targetId: number, won: boolean, sent: number)
	local attacker = rootOf(attackerId)
	if not attacker then
		return
	end
	local from = attacker.Position
	local target = rootOf(targetId)
	local look = Vector3.new(attacker.CFrame.LookVector.X, 0, attacker.CFrame.LookVector.Z)
	local to = if target then target.Position else from + (if look.Magnitude > 1e-3 then look.Unit else Vector3.zAxis) * DUMMY_DISTANCE
	local camera = workspace.CurrentCamera
	if camera and math.min((camera.CFrame.Position - from).Magnitude, (camera.CFrame.Position - to).Magnitude) > VIEW_DISTANCE then
		return
	end

	local folder = Instance.new("Folder")
	folder.Name = "RaidFx"
	folder.Parent = workspace
	local count = RaidFxController.ghostCount(sent)
	local rng = Random.new()
	local ghosts: { { body: Part, head: Part, start: Vector3, finish: Vector3, delay: number } } = {}
	for i = 1, count do
		local side = Vector3.new(rng:NextNumber(-6, 6), 0, rng:NextNumber(-6, 6))
		local body = part(Enum.PartType.Block, Vector3.new(1.6, 2.4, 1), GHOST_COLOR, folder)
		local head = part(Enum.PartType.Ball, Vector3.new(1.3, 1.3, 1.3), GHOST_COLOR, folder)
		table.insert(ghosts, {
			body = body,
			head = head,
			start = from + side * 0.5,
			finish = to + side,
			delay = (i - 1) * STAGGER,
		})
	end

	local t = 0
	local conn: RBXScriptConnection
	conn = RunService.Heartbeat:Connect(function(dt: number)
		t += dt
		for _, g in ghosts do
			local a = math.clamp((t - g.delay) / CHARGE_TIME, 0, 1)
			local flat = g.start:Lerp(g.finish, a)
			local hop = math.abs(math.sin(a * math.pi * 3)) * HOP
			local facing = g.finish - g.start
			local cf = if facing.Magnitude > 1e-3
				then CFrame.lookAlong(flat + Vector3.new(0, 1.2 + hop, 0), Vector3.new(facing.X, 0, facing.Z))
				else CFrame.new(flat + Vector3.new(0, 1.2 + hop, 0))
			g.body.CFrame = cf
			g.head.CFrame = cf * CFrame.new(0, 1.9, 0)
		end
		if t > CHARGE_TIME + count * STAGGER then
			conn:Disconnect()
		end
	end)

	-- Impact: burst + label, then clean everything.
	local impactAt = CHARGE_TIME + count * STAGGER
	task.delay(impactAt, function()
		if not folder.Parent then
			return
		end
		local color = if won then WIN_COLOR else LOSS_COLOR
		for _, g in ghosts do
			g.body.Color, g.head.Color = color, color
			TweenService:Create(g.body, TweenInfo.new(0.4), { Transparency = 1 }):Play()
			TweenService:Create(g.head, TweenInfo.new(0.4), { Transparency = 1 }):Play()
		end
		local burst = part(Enum.PartType.Ball, Vector3.one * 2, color, folder)
		burst.CFrame = CFrame.new(to + Vector3.new(0, 3, 0))
		TweenService:Create(burst, TweenInfo.new(0.6, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = Vector3.one * 22,
			Transparency = 1,
		}):Play()
		local bb = Instance.new("BillboardGui")
		bb.Size = UDim2.fromOffset(320, 80)
		bb.StudsOffset = Vector3.new(0, 8, 0)
		bb.AlwaysOnTop = true
		bb.Adornee = burst
		local label = Instance.new("TextLabel")
		label.BackgroundTransparency = 1
		label.Size = UDim2.fromScale(1, 1)
		label.Font = Enum.Font.FredokaOne
		label.TextScaled = true
		label.TextColor3 = color
		label.TextStrokeTransparency = 0
		label.Text = if won then "⚔ VICTORY!" else "🛡 DEFENDED!"
		label.Parent = bb
		bb.Parent = folder
		TweenService:Create(label, TweenInfo.new(0.8, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, 1.2), {
			TextTransparency = 1,
			TextStrokeTransparency = 1,
		}):Play()
	end)
	task.delay(impactAt + 2.2, function()
		if conn.Connected then
			conn:Disconnect()
		end
		folder:Destroy()
	end)
end

return RaidFxController.new()
