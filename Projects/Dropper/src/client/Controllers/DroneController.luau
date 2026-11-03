--!strict
--[[
	DroneController (StarterPlayerScripts.Controllers)
	Followers: every player's equipped Mining Drones float and bob behind their character.
	Visual only; driven by the replicated "EquippedDrones" player attribute ("Welder,Scrapper").

	Movement: RunService lerping on ANCHORED, client-created parts (not AlignPosition):
	  - No physics: anchored parts cost nothing in the solver, can't be pushed or flung, and never
	    collide with players or ores.
	  - No network ownership questions: parts made by this client exist only on this client, so the
	    server and other clients never simulate or replicate them.
	  - Frame-rate independent smoothing: alpha = 1 - exp(-SMOOTHING * dt), so drones trail the same
	    way at 30 or 240 FPS. AlignPosition would need unanchored parts, attachments on the
	    character and physics steps for something purely cosmetic.

	Budget: hard cap MAX_FOLLOWERS parts (pooled, never destroyed while running); players farther
	than RENDER_DISTANCE from the camera are hidden; the per-frame loop allocates no tables
	(only CFrame/Vector3 values, which are unavoidable).
	Respawn: the root part is cached per player and refreshed on CharacterAdded; while there is no
	root, that player's drones are hidden. Unequip / leave: parts go back to the pool.

	Standards: System/Memory-Management (pool with a hard cap, Maid for every connection, cleanup on
	PlayerRemoving), System/Performance budgets (one RenderStepped for all followers).
	References: LihFolk "Object Pooling", "Collectible Pickup FX" (one shared loop, no per-item tweens).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local DroneConfig = require(ReplicatedStorage:WaitForChild("DroneConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local MAX_FOLLOWERS = 45 -- 15 players x 3 drones
local RENDER_DISTANCE = 150
local SMOOTHING = 8 -- higher = snappier follow
local SNAP_DISTANCE = 40 -- teleport instead of lerping (respawn, plot teleport)
local BOB_HEIGHT = 0.4
local BOB_SPEED = 2.2
local HIDDEN_CFRAME = CFrame.new(0, -10_000, 0)

-- Slots behind the character (root space: +Z is behind, since LookVector is -Z).
local OFFSETS: { Vector3 } = {
	Vector3.new(-2.8, 2.2, 3.5),
	Vector3.new(2.8, 2.2, 3.5),
	Vector3.new(0, 3.6, 4.8),
}

type Follower = { part: BasePart, light: PointLight, owner: Player, offset: Vector3, phase: number }

type Fields = {
	_maid: Maid.Maid,
	_folder: Folder?,
	_pool: { Follower },
	_active: { Follower },
	_roots: { [Player]: BasePart },
	_playerMaids: { [Player]: Maid.Maid },
}

local DroneController = {}
DroneController.__index = DroneController

export type DroneController = typeof(setmetatable({} :: Fields, DroneController))

function DroneController.new(): DroneController
	local self: Fields = {
		_maid = Maid.new(),
		_folder = nil,
		_pool = {},
		_active = {},
		_roots = {},
		_playerMaids = {},
	}
	return setmetatable(self, DroneController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function DroneController.Init(self: DroneController)
	local folder = Instance.new("Folder")
	folder.Name = "ClientDrones"
	folder.Parent = Workspace
	self._folder = self._maid:Give(folder)
end

function DroneController.Start(self: DroneController)
	for _, player in Players:GetPlayers() do
		self:_track(player)
	end
	self._maid:Give(Players.PlayerAdded:Connect(function(player: Player)
		self:_track(player)
	end))
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:_untrack(player)
	end))
	self._maid:Give(RunService.RenderStepped:Connect(function(dt: number)
		self:_render(dt)
	end))
end

function DroneController.Destroy(self: DroneController)
	for player in self._playerMaids do
		self:_untrack(player)
	end
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Players
--------------------------------------------------------------------------------

function DroneController._track(self: DroneController, player: Player)
	if self._playerMaids[player] then
		return
	end
	local maid = Maid.new()
	self._playerMaids[player] = maid

	local function onCharacter(character: Model)
		self._roots[player] = nil
		task.spawn(function()
			local root = character:WaitForChild("HumanoidRootPart", 10)
			if root and root:IsA("BasePart") and player.Character == character then
				self._roots[player] = root
			end
		end)
	end
	maid:Give(player.CharacterAdded:Connect(onCharacter))
	maid:Give(player.CharacterRemoving:Connect(function()
		self._roots[player] = nil
	end))
	if player.Character then
		onCharacter(player.Character)
	end

	maid:Give(player:GetAttributeChangedSignal("EquippedDrones"):Connect(function()
		self:_rebuild(player)
	end))
	self:_rebuild(player)
end

function DroneController._untrack(self: DroneController, player: Player)
	local maid = self._playerMaids[player]
	self._playerMaids[player] = nil
	self._roots[player] = nil
	if maid then
		maid:Clean()
	end
	self:_release(player)
end

-- Returns every follower of `player` to the pool.
function DroneController._release(self: DroneController, player: Player)
	local active = self._active
	local i = 1
	while i <= #active do
		local f = active[i]
		if f.owner == player then
			f.part.CFrame = HIDDEN_CFRAME
			f.light.Enabled = false
			table.insert(self._pool, f)
			active[i] = active[#active]
			active[#active] = nil
		else
			i += 1
		end
	end
end

-- Rebuilds one player's followers from the replicated attribute (ignores unknown rarities).
function DroneController._rebuild(self: DroneController, player: Player)
	self:_release(player)
	local raw = player:GetAttribute("EquippedDrones")
	if typeof(raw) ~= "string" or raw == "" then
		return
	end
	local slot = 0
	for rarity in string.gmatch(raw, "[^,]+") do
		if slot >= #OFFSETS then
			break
		end
		if DroneConfig.isRarity(rarity) then
			slot += 1
			local f = self:_take()
			if not f then
				return -- at the global cap: draw fewer drones rather than more parts
			end
			local def = DroneConfig.get(rarity)
			f.owner = player
			f.offset = OFFSETS[slot]
			f.phase = slot * 2.1
			f.part.Color = def.color
			f.part.Size = Vector3.one * def.size
			f.light.Color = def.color
			f.light.Enabled = def.glow
			table.insert(self._active, f)
		end
	end
end

--------------------------------------------------------------------------------
-- Pool
--------------------------------------------------------------------------------

function DroneController._take(self: DroneController): Follower?
	local pooled = table.remove(self._pool)
	if pooled then
		return pooled
	end
	if #self._active >= MAX_FOLLOWERS then
		return nil
	end
	local part = Instance.new("Part")
	part.Name = "Drone"
	part.Shape = Enum.PartType.Ball
	part.Material = Enum.Material.Neon
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.CFrame = HIDDEN_CFRAME
	local light = Instance.new("PointLight")
	light.Range = 8
	light.Brightness = 2
	light.Enabled = false
	light.Parent = part
	part.Parent = self._folder
	local follower: Follower =
		{ part = part :: BasePart, light = light, owner = Players.LocalPlayer, offset = Vector3.zero, phase = 0 }
	return follower
end

--------------------------------------------------------------------------------
-- Per-frame update (no table allocations)
--------------------------------------------------------------------------------

function DroneController._render(self: DroneController, dt: number)
	local camera = Workspace.CurrentCamera
	local cameraPos = if camera then camera.CFrame.Position else Vector3.zero
	local alpha = 1 - math.exp(-SMOOTHING * dt)
	local t = os.clock()

	for _, f in self._active do
		local root = self._roots[f.owner]
		local part = f.part
		if not root or not root.Parent or (root.Position - cameraPos).Magnitude > RENDER_DISTANCE then
			part.CFrame = HIDDEN_CFRAME
			continue
		end
		local bob = math.sin(t * BOB_SPEED + f.phase) * BOB_HEIGHT
		local target = root.CFrame * CFrame.new(f.offset.X, f.offset.Y + bob, f.offset.Z)
		if (part.Position - target.Position).Magnitude > SNAP_DISTANCE then
			part.CFrame = target
		else
			part.CFrame = part.CFrame:Lerp(target, alpha)
		end
	end
end

return DroneController.new()
