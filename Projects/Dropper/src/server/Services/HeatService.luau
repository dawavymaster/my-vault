--!strict
--[[
	HeatService (ServerScriptService.Services)
	Active Overclock & Heat, one state per owned plot (keyed by its owner):
	  - While the owner HOLDS overclock, droppers run OVERCLOCK_MULTIPLIER x faster and Heat rises
	    HEAT_RISE_PER_SEC. Released: Heat decays HEAT_DECAY_PER_SEC. Heat is clamped to 0..HEAT_MAX.
	  - Reaching HEAT_MAX = Overheat: every dropper on the plot stops for OVERHEAT_PENALTY seconds,
	    the hold is cancelled, then droppers restart on their own. Heat keeps decaying meanwhile.
	DropperService asks GetDropModifiers() each frame; this service never touches the droppers.

	Client contract: the Overclock remote carries INTENT only (holding: boolean). The server checks
	the type, that the sender owns a plot, a token-bucket rate limit, and ignores holds during the
	penalty. All Heat math is here; the client only reads replicated attributes:
	  Player attributes  Heat (integer 0..HeatMax), HeatMax, Overclock (bool), OverheatUntil (server time or nil)

	Why ONE fixed-interval scheduler on Heartbeat (not a loop per plot / per dropper, not task.wait):
	  - One connection for every plot: cost is O(plots) per tick with zero threads to create or kill.
	  - Fixed step (HEAT_TICK = 0.1 s) via an accumulator over Heartbeat's real dt: the rates are exact
	    whatever the frame rate, and a hitch replays at most MAX_CATCHUP steps instead of a big jump.
	    A `while task.wait(0.1)` loop would drift (it resumes on frame boundaries, always late) and
	    adds a second scheduler next to the one Heartbeat already gives us.
	  - 10 Hz is plenty for a value that moves 15/s and is shown as an integer; attributes are only
	    written when the shown integer changes, so replication is ~15 writes/s per overclocking plot.

	Standards: System/Security-Standards (remote arg typed as unknown, ownership check, rate limit),
	System/Memory-Management (one Heartbeat via Maid, state dropped on PlayerRemoving),
	System/Luau-Architecture (Init creates the remote, Start connects).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local log = Logger.new("HeatService")

local MAX_CATCHUP = 5 -- steps replayed after a hitch (0.5 s); older time is dropped

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type HeatState = {
	heat: number,
	holding: boolean,
	overheatUntil: number, -- server time; 0 = running
	shownHeat: number, -- last integer written to the Heat attribute
	tokens: number, -- rate-limit bucket
	tokensAt: number, -- os.clock() of the last refill
	warned: boolean, -- rate-limit warning logged once per player
	riseRate: number, -- heat/s while held (Heat Sinks research lowers it)
	penalty: number, -- overheat seconds (Cryo Vents research lowers it)
	maxHeat: number, -- overheat threshold (Thermal Vents node raises it)
	decayRate: number, -- heat/s while released (Automated Cooling node raises it)
}

-- Tech-tree values pushed by ResearchService. Kept apart from HeatState because the
-- profile-loaded callbacks of ResearchService and DropperService run in either order.
type ResearchMods = { maxHeat: number, decayRate: number }

type Fields = {
	_maid: Maid.Maid,
	_states: { [Player]: HeatState },
	_research: { [Player]: ResearchMods },
	_remote: RemoteEvent?,
	_accumulator: number,
}

local HeatService = {}
HeatService.__index = HeatService

export type HeatService = typeof(setmetatable({} :: Fields, HeatService))

function HeatService.new(): HeatService
	local self: Fields = {
		_maid = Maid.new(),
		_states = {},
		_research = {},
		_remote = nil,
		_accumulator = 0,
	}
	return setmetatable(self, HeatService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function HeatService.Init(self: HeatService)
	self._remote = Remotes.createEvent("Overclock")
end

function HeatService.Start(self: HeatService)
	local remote = self._remote :: RemoteEvent
	self._maid:Give(remote.OnServerEvent:Connect(function(player: Player, holding: unknown)
		self:_onIntent(player, holding)
	end))

	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._states[player] = nil
		self._research[player] = nil
	end))

	self._maid:Give(RunService.Heartbeat:Connect(function(dt: number)
		local acc = math.min(self._accumulator + dt, Config.HEAT_TICK * MAX_CATCHUP)
		if acc < Config.HEAT_TICK then
			self._accumulator = acc
			return
		end
		local now = Workspace:GetServerTimeNow()
		while acc >= Config.HEAT_TICK do
			acc -= Config.HEAT_TICK
			self:_tick(Config.HEAT_TICK, now)
		end
		self._accumulator = acc
	end))
end

function HeatService.Destroy(self: HeatService)
	table.clear(self._states)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Public API (DropperService)
--------------------------------------------------------------------------------

-- Starts tracking heat for a plot owner. Visitors (no plot) are never registered,
-- so their Overclock messages are ignored.
function HeatService.Register(self: HeatService, player: Player)
	if self._states[player] then
		return
	end
	self._states[player] = {
		heat = 0,
		holding = false,
		overheatUntil = 0,
		shownHeat = 0,
		tokens = Config.OVERCLOCK_RATE,
		tokensAt = os.clock(),
		warned = false,
		riseRate = Config.HEAT_RISE_PER_SEC,
		penalty = Config.OVERHEAT_PENALTY,
		maxHeat = Config.HEAT_MAX,
		decayRate = Config.HEAT_DECAY_PER_SEC,
	}
	local mods = self._research[player]
	if mods then
		self._states[player].maxHeat = mods.maxHeat
		self._states[player].decayRate = mods.decayRate
	end
	player:SetAttribute("HeatMax", self._states[player].maxHeat)
	player:SetAttribute("Heat", 0)
	player:SetAttribute("Overclock", false)
	player:SetAttribute("OverheatUntil", nil)
end

-- Research modifiers from DropperService (on join and after each purchase). A running penalty keeps its end time.
function HeatService.SetModifiers(self: HeatService, player: Player, riseMult: number, penalty: number)
	local s = self._states[player]
	if s then
		s.riseRate = Config.HEAT_RISE_PER_SEC * riseMult
		s.penalty = penalty
	end
end

-- Tech-tree values from ResearchService (on load and after each purchase). Absolute values derived
-- from config + owned nodes, so calling this twice never stacks a bonus.
function HeatService.SetResearch(self: HeatService, player: Player, maxHeat: number, decayRate: number)
	self._research[player] = { maxHeat = maxHeat, decayRate = decayRate }
	local s = self._states[player]
	if s then
		s.maxHeat = maxHeat
		s.decayRate = decayRate
		s.heat = math.min(s.heat, maxHeat)
		player:SetAttribute("HeatMax", maxHeat)
	end
end

-- (speed multiplier for the drop interval, droppers halted?) for this frame.
function HeatService.GetDropModifiers(self: HeatService, player: Player): (number, boolean)
	local s = self._states[player]
	if not s then
		return 1, false
	end
	if s.overheatUntil > 0 then
		return 1, true
	end
	return if s.holding then Config.OVERCLOCK_MULTIPLIER else 1, false
end

function HeatService.GetHeat(self: HeatService, player: Player): number
	local s = self._states[player]
	return if s then s.heat else 0
end

--------------------------------------------------------------------------------
-- Intent (never trust the client)
--------------------------------------------------------------------------------

function HeatService._onIntent(self: HeatService, player: Player, holding: unknown)
	if typeof(holding) ~= "boolean" then
		log:Warn("_onIntent", "Rejected non-boolean overclock intent", "NET_101", { userId = player.UserId })
		return
	end
	local s = self._states[player]
	if not s then
		return -- no plot (visitor) or still loading
	end

	-- Token bucket: OVERCLOCK_RATE messages/s sustained, same burst. Cheap and allocation-free.
	local clock = os.clock()
	s.tokens = math.min(Config.OVERCLOCK_RATE, s.tokens + (clock - s.tokensAt) * Config.OVERCLOCK_RATE)
	s.tokensAt = clock
	if s.tokens < 1 then
		if not s.warned then
			s.warned = true
			log:Warn("_onIntent", "Overclock intent rate limit hit", "NET_102", { userId = player.UserId })
		end
		return
	end
	s.tokens -= 1

	if holding and s.overheatUntil > 0 then
		return -- cannot overclock during the penalty; the client must press again afterwards
	end
	if s.holding ~= holding then
		s.holding = holding
		player:SetAttribute("Overclock", holding)
	end
end

--------------------------------------------------------------------------------
-- Fixed-step simulation (all plots, one call)
--------------------------------------------------------------------------------

function HeatService._tick(self: HeatService, dt: number, now: number)
	for player, s in self._states do
		-- Penalty over: droppers resume (DropperService sees halted = false next frame).
		if s.overheatUntil > 0 and now >= s.overheatUntil then
			s.overheatUntil = 0
			player:SetAttribute("OverheatUntil", nil)
		end

		local heat, overheated =
			Config.stepHeat(s.heat, s.holding and s.overheatUntil == 0, dt, s.riseRate, s.maxHeat, s.decayRate)
		s.heat = heat
		if overheated then
			s.overheatUntil = now + s.penalty
			s.holding = false
			player:SetAttribute("Overclock", false)
			player:SetAttribute("OverheatUntil", s.overheatUntil)
		end

		local shown = math.floor(heat + 0.5)
		if shown ~= s.shownHeat then
			s.shownHeat = shown
			player:SetAttribute("Heat", shown)
		end
	end
end

return HeatService.new()
