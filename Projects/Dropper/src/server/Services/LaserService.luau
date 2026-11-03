--!strict
--[[
	LaserService (ServerScriptService.Services)
	Overcharge Mining Laser: grants the Tool on every spawn and validates every HeatOre hit before
	DropperService:HeatOre applies it. Client raycasts, server validates; the server never trusts
	a stack count or value from the client (the client sends ONLY a dropId).

	HeatOre(dropId) validation, cheapest first; every failure is silently ignored (no error(), no
	reply), with at most a debug log line so spam cannot flood the output either:
	  a. type: non-empty string, <= MAX_DROP_ID_LENGTH
	  b. rate: >= LASER_MIN_INTERVAL (0.18 s) since the last ACCEPTED hit; violations add a strike,
	     LASER_MAX_STRIKES strikes produce one debug line and reset (accepted hits decay strikes)
	  c. the laser Tool is equipped right now (the character holds it; tools replicate to the server)
	  d. range: the character is within LASER_RANGE of their own conveyor
	  e. ownership: DropperService:HeatOre only finds ids in that player's own belt ores
	     (state.heatable), so a stolen or guessed id from another plot does nothing
	Reaching MAX_HEAT_STACKS fires OreOvercharged to ALL clients (see the Remotes note in the README:
	every player sees the glowing ore; cost is at most one tiny event per ore, ever).

	The ore ids are server-generated integers, so they are unguessable only in the "not yours" sense;
	that is fine: e. makes any id useless unless it is one of your own ores on the belt.

	Standards: System/Security-Standards (remote arg typed unknown, rate limit, ownership + sanity
	checks), System/Memory-Management (per-player tables cleared on PlayerRemoving; tool destroyed
	with the Backpack/character), System/Luau-Architecture (Init creates remotes, Start connects).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local DropperService = require(script.Parent:WaitForChild("DropperService"))
local PlotService = require(script.Parent:WaitForChild("PlotService"))

local log = Logger.new("LaserService")

type Fields = {
	_maid: Maid.Maid,
	_playerMaids: { [Player]: Maid.Maid },
	_lastHit: { [Player]: number },
	_strikes: { [Player]: number },
	_heatRemote: RemoteEvent?,
	_overchargedRemote: RemoteEvent?,
}

local LaserService = {}
LaserService.__index = LaserService

export type LaserService = typeof(setmetatable({} :: Fields, LaserService))

function LaserService.new(): LaserService
	local self: Fields = {
		_maid = Maid.new(),
		_playerMaids = {},
		_lastHit = {},
		_strikes = {},
		_heatRemote = nil,
		_overchargedRemote = nil,
	}
	return setmetatable(self, LaserService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function LaserService.Init(self: LaserService)
	self._heatRemote = Remotes.createEvent("HeatOre")
	self._overchargedRemote = Remotes.createEvent("OreOvercharged")
end

function LaserService.Start(self: LaserService)
	local heatRemote = self._heatRemote :: RemoteEvent
	self._maid:Give(heatRemote.OnServerEvent:Connect(function(player: Player, dropId: unknown)
		self:_onHeat(player, dropId)
	end))

	self._maid:Give(Players.PlayerAdded:Connect(function(player: Player)
		self:_bindPlayer(player)
	end))
	for _, player in Players:GetPlayers() do
		self:_bindPlayer(player)
	end
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		local maid = self._playerMaids[player]
		self._playerMaids[player] = nil
		self._lastHit[player] = nil
		self._strikes[player] = nil
		if maid then
			maid:Clean()
		end
	end))
end

function LaserService.Destroy(self: LaserService)
	for player in self._playerMaids do
		local maid = self._playerMaids[player]
		self._playerMaids[player] = nil
		maid:Clean()
	end
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Tool grant (server-side, every spawn: the Backpack is rebuilt on respawn)
--------------------------------------------------------------------------------

local function buildTool(): Tool
	local tool = Instance.new("Tool")
	tool.Name = Config.LASER_TOOL_NAME
	tool.ToolTip = "Hold on your ores to overcharge them (+2% each, max +50%)"
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.Grip = CFrame.new(0, -0.2, 0.6)

	local handle = Instance.new("Part")
	handle.Name = "Handle"
	handle.Size = Vector3.new(0.6, 0.8, 2.4)
	handle.Color = Color3.fromRGB(60, 65, 80)
	handle.Material = Enum.Material.Metal
	handle.CanCollide = false
	handle.Massless = true
	handle.Parent = tool

	local emitter = Instance.new("Part")
	emitter.Name = "Emitter"
	emitter.Size = Vector3.new(0.35, 0.35, 0.5)
	emitter.Color = Color3.fromRGB(255, 120, 40)
	emitter.Material = Enum.Material.Neon
	emitter.CanCollide = false
	emitter.Massless = true
	emitter.CFrame = handle.CFrame * CFrame.new(0, 0.1, -1.3)
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = handle
	weld.Part1 = emitter
	weld.Parent = emitter
	emitter.Parent = tool

	-- The beam's origin. Tool forward is the handle's -Z (default GripForward).
	local barrel = Instance.new("Attachment")
	barrel.Name = "Barrel"
	barrel.Position = Vector3.new(0, 0.1, -1.6)
	barrel.Parent = handle
	return tool
end

function LaserService._bindPlayer(self: LaserService, player: Player)
	if self._playerMaids[player] then
		return
	end
	local maid = Maid.new()
	self._playerMaids[player] = maid
	local function grant()
		local backpack = player:WaitForChild("Backpack", 10)
		if not backpack or player.Parent ~= Players then
			return
		end
		local character = player.Character
		local has = backpack:FindFirstChild(Config.LASER_TOOL_NAME)
			or (character and character:FindFirstChild(Config.LASER_TOOL_NAME))
		if not has then
			buildTool().Parent = backpack
		end
	end
	maid:Give(player.CharacterAdded:Connect(function()
		task.defer(grant) -- the new Backpack exists after CharacterAdded settles
	end))
	if player.Character then
		task.defer(grant)
	end
end

--------------------------------------------------------------------------------
-- HeatOre (never trust the client)
--------------------------------------------------------------------------------

function LaserService._onHeat(self: LaserService, player: Player, dropId: unknown)
	-- a. Type: a short non-empty string. Anything else is ignored.
	if typeof(dropId) ~= "string" or #dropId == 0 or #dropId > Config.MAX_DROP_ID_LENGTH then
		return
	end

	-- b. Rate: one accepted hit per LASER_MIN_INTERVAL. Excess is dropped; strikes only feed a debug line.
	local clock = os.clock()
	if clock - (self._lastHit[player] or 0) < Config.LASER_MIN_INTERVAL then
		local strikes = (self._strikes[player] or 0) + 1
		if strikes >= Config.LASER_MAX_STRIKES then
			log:Debug("_onHeat", "HeatOre rate limit exceeded repeatedly", { userId = player.UserId })
			strikes = 0
		end
		self._strikes[player] = strikes
		return
	end
	self._lastHit[player] = clock
	self._strikes[player] = math.max(0, (self._strikes[player] or 0) - 1)

	-- c. The laser must be in hand right now.
	local character = player.Character
	local tool = character and character:FindFirstChild(Config.LASER_TOOL_NAME)
	if not (tool and tool:IsA("Tool")) then
		return
	end

	-- d. Range: near their own conveyor (ores are logical, so the belt is the position we can check).
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local plot = PlotService:GetPlot(player)
	local conveyor = plot and plot.model:FindFirstChild("Conveyor")
	if
		not (root and root:IsA("BasePart") and conveyor and conveyor:IsA("BasePart"))
		or (root.Position - conveyor.Position).Magnitude > Config.LASER_RANGE
	then
		return
	end

	-- e. Ownership + apply (DropperService only knows this player's own belt ores).
	local stacks, overcharged = DropperService:HeatOre(player, dropId :: string)
	if stacks and overcharged then
		local remote = self._overchargedRemote
		if remote then
			remote:FireAllClients(dropId) -- everyone sees it glow; once per ore, so the cost is tiny
		end
	end
end

return LaserService.new()
