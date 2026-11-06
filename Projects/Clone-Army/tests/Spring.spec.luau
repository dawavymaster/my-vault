--!strict
-- Spec: Projects/Clone-Army/src/shared/Spring.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Spring = require(ReplicatedStorage:WaitForChild("Spring"))

local function run(s: Spring.Spring, seconds: number, onStep: ((Spring.Spring) -> ())?)
	for _ = 1, math.floor(seconds * 60) do
		Spring.step(s, 1 / 60)
		if onStep then
			onStep(s)
		end
	end
end

describe("Spring.new", function()
	it("starts at rest on its target", function()
		local s = Spring.new(5, 20, 1)
		expect(s.position).toBe(5)
		expect(s.target).toBe(5)
		expect(s.velocity).toBe(0)
		expect(Spring.settled(s)).toBe(true)
	end)
end)

describe("Spring.step", function()
	it("critically damped: reaches the target and never overshoots", function()
		local s = Spring.new(0, 20, 1)
		s.target = 1000
		local maxSeen = 0
		run(s, 2, function(sp)
			maxSeen = math.max(maxSeen, sp.position)
		end)
		expect(maxSeen <= 1000 + 1e-6).toBe(true)
		expect(Spring.settled(s)).toBe(true)
	end)
	it("underdamped: overshoots then settles", function()
		local s = Spring.new(0, 30, 0.35)
		s.target = 1
		local maxSeen = 0
		run(s, 3, function(sp)
			maxSeen = math.max(maxSeen, sp.position)
		end)
		expect(maxSeen > 1).toBe(true)
		expect(Spring.settled(s)).toBe(true)
	end)
	it("ignores junk dt and survives a long hitch", function()
		local s = Spring.new(0, 30, 1)
		s.target = 1
		Spring.step(s, 0 / 0)
		Spring.step(s, -1)
		expect(s.position).toBe(0)
		Spring.step(s, 10)
		expect(s.position == s.position and math.abs(s.position) < 10).toBe(true)
	end)
end)

describe("Spring.impulse", function()
	it("moves away from the target and comes back", function()
		local s = Spring.new(1, 30, 0.4)
		Spring.impulse(s, -6)
		Spring.step(s, 1 / 60)
		expect(s.position < 1).toBe(true)
		run(s, 3)
		expect(Spring.settled(s)).toBe(true)
	end)
end)

describe("Spring.snap", function()
	it("jumps to a value at rest", function()
		local s = Spring.new(0, 20, 1)
		Spring.impulse(s, 50)
		Spring.snap(s, 1e12)
		expect(s.position).toBe(1e12)
		expect(Spring.settled(s)).toBe(true)
	end)
end)

describe("Spring.settled", function()
	it("is relative to the target size", function()
		local s = Spring.new(0, 20, 1)
		Spring.snap(s, 1e12)
		s.position = 1e12 - 1000 -- 1e-9 relative: settled
		expect(Spring.settled(s)).toBe(true)
		s.position = 0.5e12
		expect(Spring.settled(s)).toBe(false)
	end)
end)
