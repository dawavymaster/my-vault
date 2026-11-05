--!strict
--[[
	Spring (ReplicatedStorage)
	Damped spring for UI motion: button squash/bounce (damping < 1) and number roll-ups
	(damping = 1, never overshoots, so a counter never shows more than it has). Pure maths;
	the caller steps it from RenderStepped and reads .position.
	speed = angular frequency (rad/s); higher = snappier. Fixed substeps keep it stable at low FPS.
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/Spring.spec.luau
]]

export type Spring = {
	position: number,
	velocity: number,
	target: number,
	speed: number,
	damping: number,
}

local Spring = {}

local SUBSTEP = 1 / 240
local MAX_DT = 0.1 -- a long hitch jumps at most this far, no explosion
local SETTLE_EPS = 1e-3

function Spring.new(position: number, speed: number, damping: number): Spring
	return { position = position, velocity = 0, target = position, speed = speed, damping = damping }
end

-- Advances by dt seconds (semi-implicit Euler in fixed substeps).
function Spring.step(s: Spring, dt: number)
	if dt ~= dt or dt <= 0 then
		return
	end
	local remaining = math.min(dt, MAX_DT)
	local w = s.speed
	local k, c = w * w, 2 * s.damping * w
	while remaining > 0 do
		local h = math.min(SUBSTEP, remaining)
		s.velocity += (k * (s.target - s.position) - c * s.velocity) * h
		s.position += s.velocity * h
		remaining -= h
	end
end

-- Kick it (e.g. a tap squash): adds velocity without moving the target.
function Spring.impulse(s: Spring, velocity: number)
	s.velocity += velocity
end

-- Jump straight to a value (e.g. first sync, so counters don't roll up from 0 on join).
function Spring.snap(s: Spring, value: number)
	s.position, s.target, s.velocity = value, value, 0
end

-- Close enough to rest, relative to the target's size (so 1e12 counters settle too).
function Spring.settled(s: Spring): boolean
	local scale = math.max(1, math.abs(s.target))
	return math.abs(s.target - s.position) <= SETTLE_EPS * scale and math.abs(s.velocity) <= SETTLE_EPS * scale
end

return table.freeze(Spring)
