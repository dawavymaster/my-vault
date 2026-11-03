--!strict
--[[
	OrePool (ServerScriptService)
	Server-side ore records shared by DropperService (belt), ForgeService (merge queue) and
	SplitterService (paths). An ore is a plain table, never an Instance: the server has no ore parts.

	Life of an ore (`state`):
	  "belt"     on the conveyor (DropperService)
	  "queued"   in a forge's FIFO ring buffer
	  "waiting"  parked in the forge's per-tier slot until a same-tier partner arrives
	  "out"      left the forge (merged, timed out or overflowed), ready for the splitter
	  "transit"  on Path A or B (SplitterService), reward pending
	  "free"     back in this pool

	Every hand-off checks the state, so a stale or duplicated reference is rejected instead of
	paying twice. `id` changes on every acquire, so a recycled table never looks like its old self.

	Standards: System/Memory-Management (pool with a hard cap, reset on reuse; nothing to clean up:
	no instances, no connections). Not a Service: it lives outside the Services folder, so Runtime
	never tries to Init/Start it.
]]

export type OreState = "free" | "belt" | "queued" | "waiting" | "out" | "transit"

export type Ore = {
	id: number,
	tier: number,
	value: number, -- Credits this ore is worth (fixed by the server when it is made)
	state: OreState,
	arriveAt: number, -- "belt": reaches BeltEnd; "transit": reaches the pod/terminal
	enteredAt: number, -- forge: when it entered the queue / started waiting
	path: "A" | "B", -- "transit" only
	amount: number, -- "transit" only: reward paid on arrival
	baseValue: number, -- value before laser heat (value = Config.heatedValue(baseValue, heatStacks))
	heatStacks: number, -- Overcharge Laser stacks, 0..MAX_HEAT_STACKS (server-counted only)
	dropId: string, -- "belt" ores: the id clients see as the ball's DropID attribute ("" otherwise)
}

local MAX_FREE = 1024 -- keep at most this many idle records (a burst beyond it is left to the GC)

local OrePool = {}

local free: { Ore } = {}
local nextId = 0

function OrePool.acquire(tier: number, value: number, state: OreState): Ore
	nextId += 1
	local ore = table.remove(free)
	if ore then
		ore.id = nextId
		ore.tier = tier
		ore.value = value
		ore.state = state
		ore.arriveAt = 0
		ore.enteredAt = 0
		ore.path = "A"
		ore.amount = 0
		ore.baseValue = value
		ore.heatStacks = 0
		ore.dropId = ""
		return ore
	end
	return {
		id = nextId,
		tier = tier,
		value = value,
		state = state,
		arriveAt = 0,
		enteredAt = 0,
		path = "A",
		amount = 0,
		baseValue = value,
		heatStacks = 0,
		dropId = "",
	}
end

-- Safe to call twice: a record that is already free is ignored.
function OrePool.release(ore: Ore)
	if ore.state == "free" then
		return
	end
	ore.state = "free"
	if #free < MAX_FREE then
		table.insert(free, ore)
	end
end

-- Test hook: idle records currently held.
function OrePool.freeCount(): number
	return #free
end

return table.freeze(OrePool)
