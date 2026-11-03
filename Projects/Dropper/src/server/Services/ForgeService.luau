--!strict
--[[
	ForgeService (ServerScriptService.Services)
	Combiner Forge: a per-plot merge machine. Ores that reach the belt end on a plot that owns the
	Combiner Forge upgrade are pushed into that plot's FIFO queue. The forge pairs ores of the SAME
	tier: both are destroyed (returned to OrePool) and one ore of tier + 1 is made, worth
	DropperConfig.mergeValue. Unpaired ores leave after FORGE_MAX_WAIT; top-tier ores leave at once.

	Data per plot (no allocation after the first ore):
	  queue    ring buffer of FORGE_QUEUE_CAPACITY slots (head + count, O(1) push/pop, no table.remove(t, 1) shifting)
	  waiting  one slot per tier: the ore waiting for a partner (at most MAX_ORE_TIER ores park here)

	Why a time-sliced loop (one thread for ALL forges):
	  - Merging is cheap per ore, but a full queue on every plot plus chain merges can spike. The loop
	    measures os.clock() and yields with task.wait() once it has used FORGE_BUDGET (1 ms) this frame,
	    then resumes exactly where it stopped. Worst case the queue drains over a few frames; the
	    Heartbeat that runs droppers, physics and remotes is never starved.
	  - One thread instead of one per plot or per ore: no thread churn, and a fixed upper bound on
	    forge cost per frame no matter how many plots are full.
	  - State survives the yield safely: forges are copied into a reused `_order` array before the
	    pass (no `next()` on a table that changed during a yield), and each forge has an `alive`
	    flag checked after every yield.

	Validation (never pays twice): an ore is accepted only in state "belt"; a dequeued ore must still
	be "queued"; a partner must still be "waiting" with the same tier and must not be the same table.
	Anything else is dropped from the forge and logged (it means a bug, not a client: clients cannot
	reach this module).

	Standards: System/Luau-Architecture (Service, Init/Start), System/Memory-Management (one thread
	owned by the Maid, per-player forge dropped and its ores released on PlayerRemoving),
	System/Performance budgets (FORGE_BUDGET per frame).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local OrePool = require(script.Parent.Parent:WaitForChild("OrePool"))

local log = Logger.new("ForgeService")

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Ore = OrePool.Ore

-- Where finished ores go (wired by DropperService to SplitterService).
export type OutputSink = (player: Player, ore: Ore, now: number) -> ()

type Forge = {
	owner: Player,
	alive: boolean,
	queue: { [number]: Ore }, -- ring buffer, read by slot index only (never `#`), so empty slots are nil
	head: number, -- slot of the oldest ore (1-based)
	count: number,
	waiting: { [number]: Ore }, -- [tier] -> ore waiting for a partner
}

type Fields = {
	_maid: Maid.Maid,
	_forges: { [Player]: Forge },
	_order: { Forge }, -- reused every pass: a stable list to walk across yields
	_maxTier: { [Player]: number }, -- highest tier a merge may make (Alloy Blueprints node raises it)
	_output: OutputSink?,
	_merges: number, -- lifetime counters (debug / tests)
	_rejected: number,
}

local ForgeService = {}
ForgeService.__index = ForgeService

export type ForgeService = typeof(setmetatable({} :: Fields, ForgeService))

function ForgeService.new(): ForgeService
	local self: Fields = {
		_maid = Maid.new(),
		_forges = {},
		_order = {},
		_maxTier = {},
		_output = nil,
		_merges = 0,
		_rejected = 0,
	}
	return setmetatable(self, ForgeService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function ForgeService.Init(_self: ForgeService) end

function ForgeService.Start(self: ForgeService)
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:Remove(player)
	end))
	self._maid:Give(task.spawn(function()
		self:_run()
	end))
end

function ForgeService.Destroy(self: ForgeService)
	for player in self._forges do
		self:Remove(player)
	end
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Ring buffer
--------------------------------------------------------------------------------

local function newForge(owner: Player): Forge
	-- table.create preallocates the array part once; slots are then only overwritten.
	return {
		owner = owner,
		alive = true,
		queue = table.create(Config.FORGE_QUEUE_CAPACITY),
		head = 1,
		count = 0,
		waiting = table.create(Config.MAX_ORE_TIER),
	}
end

-- O(1). False when the queue is full.
local function push(forge: Forge, ore: Ore, now: number): boolean
	local cap = Config.FORGE_QUEUE_CAPACITY
	if forge.count >= cap then
		return false
	end
	local slot = (forge.head + forge.count - 1) % cap + 1
	forge.queue[slot] = ore
	forge.count += 1
	ore.state = "queued"
	ore.enteredAt = now
	return true
end

-- O(1). nil when empty. The slot is cleared so the ore is not kept alive by the buffer.
local function pop(forge: Forge): Ore?
	if forge.count == 0 then
		return nil
	end
	local slot = forge.head
	local ore = forge.queue[slot]
	forge.queue[slot] = nil
	forge.head = slot % Config.FORGE_QUEUE_CAPACITY + 1
	forge.count -= 1
	return ore
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Called once by DropperService.Init.
function ForgeService.SetOutput(self: ForgeService, sink: OutputSink)
	self._output = sink
end

-- Pushes a belt ore into the player's forge. Returns false if the ore was NOT taken
-- (wrong state, bad tier, or the queue is full); the caller then routes it straight on.
function ForgeService.Enqueue(self: ForgeService, player: Player, ore: Ore, now: number): boolean
	if ore.state ~= "belt" or not Config.isOreTier(ore.tier) then
		self:_reject("Enqueue", ore)
		return false
	end
	local forge = self._forges[player]
	if not forge then
		forge = newForge(player)
		self._forges[player] = forge
	end
	return push(forge, ore, now)
end

-- Set by ResearchService on load and after each purchase (absolute value, idempotent).
function ForgeService.SetMaxTier(self: ForgeService, player: Player, tier: number)
	self._maxTier[player] = math.clamp(math.floor(tier), 1, Config.MAX_ORE_TIER)
end

-- Drops the player's forge and releases every ore it holds (leave, or forge removed by a reset).
function ForgeService.Remove(self: ForgeService, player: Player)
	self._maxTier[player] = nil
	local forge = self._forges[player]
	if not forge then
		return
	end
	self._forges[player] = nil
	forge.alive = false
	while forge.count > 0 do
		local ore = pop(forge)
		if ore then
			OrePool.release(ore)
		end
	end
	for tier = 1, Config.MAX_ORE_TIER do
		local ore = forge.waiting[tier]
		if ore then
			OrePool.release(ore)
			forge.waiting[tier] = nil
		end
	end
end

-- Ores currently held (queued + waiting). For the HUD and tests.
function ForgeService.GetLoad(self: ForgeService, player: Player): number
	local forge = self._forges[player]
	if not forge then
		return 0
	end
	local n = forge.count
	for tier = 1, Config.MAX_ORE_TIER do
		if forge.waiting[tier] then
			n += 1
		end
	end
	return n
end

function ForgeService.GetStats(self: ForgeService): (number, number)
	return self._merges, self._rejected
end

--------------------------------------------------------------------------------
-- Processing
--------------------------------------------------------------------------------

function ForgeService._reject(self: ForgeService, fn: string, ore: Ore)
	self._rejected += 1
	log:Warn(fn, `Rejected ore in state '{ore.state}' (tier {ore.tier})`, "GEN_001", { oreId = ore.id })
end

function ForgeService._emit(self: ForgeService, forge: Forge, ore: Ore, now: number)
	ore.state = "out"
	local sink = self._output
	if sink then
		sink(forge.owner, ore, now)
	else
		OrePool.release(ore) -- not wired (tests): never leak
	end
end

-- Handles the oldest queued ore: park it, merge it, or let it through.
function ForgeService._processOne(self: ForgeService, forge: Forge, now: number)
	local ore = pop(forge)
	if not ore then
		return
	end
	if ore.state ~= "queued" then
		self:_reject("_processOne", ore) -- duplicate or stale reference: skip, never pay twice
		return
	end

	-- Ores at this plot's merge cap leave at once (tier 4 until Alloy Blueprints, then the top tier).
	local tier = ore.tier
	if tier >= (self._maxTier[forge.owner] or Config.BASE_FORGE_MAX_TIER) then
		self:_emit(forge, ore, now)
		return
	end

	local partner = forge.waiting[tier]
	if partner and partner ~= ore and partner.state == "waiting" and partner.tier == tier then
		forge.waiting[tier] = nil
		local value = Config.mergeValue(tier, partner.value, ore.value) :: number
		OrePool.release(partner)
		OrePool.release(ore)
		self._merges += 1

		local merged = OrePool.acquire(tier + 1, value, "belt")
		if not (Config.FORGE_CHAIN_MERGES and push(forge, merged, now)) then
			self:_emit(forge, merged, now)
		end
		return
	end

	-- No valid partner: this ore waits. A slot holding an invalid ore is simply overwritten.
	forge.waiting[tier] = ore
	ore.state = "waiting"
	ore.enteredAt = now
end

-- Lets ores that waited too long leave unmerged (at most MAX_ORE_TIER checks per forge).
function ForgeService._expire(self: ForgeService, forge: Forge, now: number)
	for tier = 1, Config.MAX_ORE_TIER do
		local ore = forge.waiting[tier]
		if ore and now - ore.enteredAt >= Config.FORGE_MAX_WAIT then
			forge.waiting[tier] = nil
			self:_emit(forge, ore, now)
		end
	end
end

-- The single forge thread. See the header for the budget rationale.
function ForgeService._run(self: ForgeService)
	local order = self._order
	while true do
		local now = Workspace:GetServerTimeNow()
		local sliceStart = os.clock()

		table.clear(order)
		for _, forge in self._forges do
			table.insert(order, forge)
		end

		for i = 1, #order do
			local forge = order[i]
			while forge.alive and forge.count > 0 do
				self:_processOne(forge, now)
				if os.clock() - sliceStart >= Config.FORGE_BUDGET then
					task.wait() -- budget spent: finish next frame
					now = Workspace:GetServerTimeNow()
					sliceStart = os.clock()
				end
			end
			if forge.alive then
				self:_expire(forge, now)
			end
		end

		table.clear(order) -- do not hold forges of players who leave while we sleep
		task.wait()
	end
end

return ForgeService.new()
