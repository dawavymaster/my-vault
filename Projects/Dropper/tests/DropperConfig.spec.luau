--!strict
-- Spec: Projects/Dropper/src/shared/DropperConfig.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))

describe("DropperConfig", function()
	describe("costFor", function()
		it("is baseCost at level 0 and grows exponentially", function()
			expect(Config.costFor("BallValue", 0)).toBe(10)
			expect(Config.costFor("BallValue", 1)).toBe(math.floor(10 * 1.15))
			expect(Config.costFor("BallValue", 10)).toBe(math.floor(10 * 1.15 ^ 10))
		end)
		it("returns nil at max level", function()
			expect(Config.costFor("BallValue", 50)).toBeNil()
			expect(Config.costFor("ConveyorSpeed", 20)).toBeNil()
		end)
	end)

	describe("computeStats", function()
		it("matches the spec at level 0", function()
			local s = Config.computeStats(Config.newLevels())
			expect(s.ballValue).toBe(1)
			expect(s.dropInterval).toBe(2)
			expect(s.beltSpeed).toBe(4)
			expect(s.extraBallChance).toBe(0)
			expect(s.multiplier).toBe(1)
		end)
		it("never drops faster than 0.2 s, even past the cap", function()
			local levels = Config.newLevels()
			levels.DropperSpeed = Config.getUpgrade("DropperSpeed").maxLevel
			expect(Config.computeStats(levels).dropInterval).toBeCloseTo(0.2, 5)
			levels.DropperSpeed = 999
			expect(Config.computeStats(levels).dropInterval).toBe(0.2)
		end)
		it("adds +1 value per Ball Value level and doubles per multiplier level", function()
			local levels = Config.newLevels()
			levels.BallValue = 4
			levels.BallMultiplier = 2
			local s = Config.computeStats(levels)
			expect(s.ballValue * s.multiplier).toBe(20)
		end)
	end)

	describe("isUnlocked", function()
		it("gates Multi-Drop on Ball Value 10", function()
			local levels = Config.newLevels()
			expect(Config.isUnlocked("MultiDrop", levels, 0)).toBe(false)
			levels.BallValue = 10
			expect(Config.isUnlocked("MultiDrop", levels, 0)).toBe(true)
		end)
		it("gates Ball Multiplier on lifetime earnings", function()
			local levels = Config.newLevels()
			expect(Config.isUnlocked("BallMultiplier", levels, 99_999)).toBe(false)
			expect(Config.isUnlocked("BallMultiplier", levels, 100_000)).toBe(true)
		end)
	end)

	describe("isUpgradeId", function()
		it("rejects non-strings and unknown ids", function()
			expect(Config.isUpgradeId("BallValue")).toBe(true)
			expect(Config.isUpgradeId("Nope")).toBe(false)
			expect(Config.isUpgradeId(5)).toBe(false)
			expect(Config.isUpgradeId(nil)).toBe(false)
		end)
	end)

	describe("formatNumber", function()
		it("abbreviates large numbers", function()
			expect(Config.formatNumber(999)).toBe("999")
			expect(Config.formatNumber(1234)).toBe("1.23K")
			expect(Config.formatNumber(56_700_000)).toBe("56.7M")
		end)
	end)

	describe("effectText", function()
		it("shows now -> next, and only now at max", function()
			local levels = Config.newLevels()
			expect(Config.effectText("BallValue", levels)).toBe("1/ball -> 2/ball")
			levels.BallValue = 50
			expect(Config.effectText("BallValue", levels)).toBe("51/ball")
		end)
	end)
end)
