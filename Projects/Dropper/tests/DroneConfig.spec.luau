--!strict
-- Spec: Projects/Dropper/src/shared/DroneConfig.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local DroneConfig = require(ReplicatedStorage:WaitForChild("DroneConfig"))

describe("DroneConfig", function()
	describe("weights", function()
		it("sum to exactly 100 and match the spec", function()
			expect(DroneConfig.TOTAL_WEIGHT).toBe(100)
			expect(DroneConfig.get("Scrapper").weight).toBe(60)
			expect(DroneConfig.get("Welder").weight).toBe(30)
			expect(DroneConfig.get("PlasmaBot").weight).toBe(9)
			expect(DroneConfig.get("VoidWalker").weight).toBe(1)
		end)
		it("map unit values to rarities at the exact boundaries", function()
			expect(DroneConfig.rollFromUnit(0)).toBe("Scrapper")
			expect(DroneConfig.rollFromUnit(0.5999)).toBe("Scrapper")
			expect(DroneConfig.rollFromUnit(0.6)).toBe("Welder")
			expect(DroneConfig.rollFromUnit(0.8999)).toBe("Welder")
			expect(DroneConfig.rollFromUnit(0.9)).toBe("PlasmaBot")
			expect(DroneConfig.rollFromUnit(0.9899)).toBe("PlasmaBot")
			expect(DroneConfig.rollFromUnit(0.99)).toBe("VoidWalker")
			expect(DroneConfig.rollFromUnit(1)).toBe("VoidWalker")
		end)
		it("produce the expected distribution over 100k seeded rolls (within 0.5 points)", function()
			local rng = Random.new(12345) -- fixed seed: reproducible
			local counts: { [string]: number } = {}
			local n = 100_000
			for _ = 1, n do
				local r = DroneConfig.roll(rng)
				counts[r] = (counts[r] or 0) + 1
			end
			for _, id in DroneConfig.order() do
				local pct = (counts[id] or 0) / n * 100
				expect(math.abs(pct - DroneConfig.get(id).weight) < 0.5).toBe(true)
			end
		end)
	end)

	describe("boosts", function()
		it("sum additively", function()
			local b = DroneConfig.computeBoosts({ "Scrapper", "Scrapper", "Welder" })
			expect(b.ore).toBeCloseTo(0.2, 5)
			expect(b.speed).toBeCloseTo(0.15, 5)
			local v = DroneConfig.computeBoosts({ "VoidWalker" })
			expect(v.ore).toBe(1)
			expect(v.speed).toBe(0.25)
			local none = DroneConfig.computeBoosts({ "Nope" })
			expect(none.ore).toBe(0)
		end)
		it("stack additively with the rebirth bonus, and speed multiplies overclock", function()
			local b = DroneConfig.computeBoosts({ "VoidWalker", "PlasmaBot", "Scrapper" })
			expect(DroneConfig.finalOreMultiplier(b.ore, 0.5 * 2)).toBeCloseTo(3.6, 5)
			expect(DroneConfig.finalSpeedMultiplier(b.speed, 3)).toBeCloseTo(3.75, 5)
			expect(DroneConfig.finalOreMultiplier(0, 0)).toBe(1)
			expect(DroneConfig.finalSpeedMultiplier(0, 1)).toBe(1)
		end)
	end)

	it("validates untrusted rarities", function()
		expect(DroneConfig.isRarity("Welder")).toBe(true)
		expect(DroneConfig.isRarity("Plasma-Bot")).toBe(false) -- display name, not the id
		expect(DroneConfig.isRarity(1)).toBe(false)
	end)
end)
