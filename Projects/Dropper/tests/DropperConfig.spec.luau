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

	describe("factory math", function()
		it("merges two same-tier ores into a bonus-weighted value, never at the top tier", function()
			expect(Config.mergeValue(1, 10, 10)).toBe(20 * Config.getOreTier(2).mergeBonus)
			expect(Config.mergeValue(Config.MAX_ORE_TIER, 10, 10)).toBeNil()
		end)
		it("validates untrusted tiers", function()
			expect(Config.isOreTier(1)).toBe(true)
			expect(Config.isOreTier(Config.MAX_ORE_TIER)).toBe(true)
			expect(Config.isOreTier(0)).toBe(false)
			expect(Config.isOreTier(1.5)).toBe(false)
			expect(Config.isOreTier(Config.MAX_ORE_TIER + 1)).toBe(false)
			expect(Config.isOreTier("1")).toBe(false)
		end)
		it("routes by the tier threshold and pays at least 1 Research Data", function()
			local t = Config.SPLITTER_RESEARCH_MIN_TIER
			expect(Config.splitPath(t - 1)).toBe("A")
			expect(Config.splitPath(t)).toBe("B")
			expect(Config.researchFor(1)).toBe(1)
			expect(Config.researchFor(1000)).toBe(math.floor(1000 * Config.RESEARCH_PER_VALUE))
		end)
		it("heats while held, overheats at the cap, and decays to 0 when released", function()
			local heat, over = Config.stepHeat(0, true, 1)
			expect(heat).toBe(Config.HEAT_RISE_PER_SEC)
			expect(over).toBe(false)
			heat, over = Config.stepHeat(Config.HEAT_MAX - 1, true, 1)
			expect(heat).toBe(Config.HEAT_MAX)
			expect(over).toBe(true)
			heat, over = Config.stepHeat(2, false, 1)
			expect(heat).toBe(0)
			expect(over).toBe(false)
		end)
		it("unlocks the Combiner Forge as a one-level upgrade that turns stats.forge on", function()
			local levels = Config.newLevels()
			expect(Config.computeStats(levels).forge).toBe(false)
			levels.CombinerForge = 1
			expect(Config.computeStats(levels).forge).toBe(true)
			expect(Config.costFor("CombinerForge", 1)).toBeNil()
		end)
	end)

	describe("research tree", function()
		it("is paid in Research Data and locked until the Forge is owned", function()
			local levels = Config.newLevels()
			for _, id in { "OreGrade", "HeatSinks", "CryoVents", "CargoContracts" } do
				expect(Config.costCurrency(id)).toBe("Research")
				expect(Config.isUnlocked(id, levels, 1e9)).toBe(false)
			end
			expect(Config.costCurrency("BallValue")).toBe("Currency")
			levels.CombinerForge = 1
			expect(Config.isUnlocked("OreGrade", levels, 0)).toBe(true)
		end)
		it("turns levels into stats at the caps", function()
			local levels = Config.newLevels()
			local base = Config.computeStats(levels)
			expect(base.tier2Chance).toBe(0)
			expect(base.heatRiseMult).toBe(1)
			expect(base.overheatPenalty).toBe(Config.OVERHEAT_PENALTY)
			expect(base.creditMult).toBe(1)
			levels.OreGrade, levels.HeatSinks, levels.CryoVents, levels.CargoContracts = 10, 5, 5, 10
			local s = Config.computeStats(levels)
			expect(s.tier2Chance).toBeCloseTo(0.4, 5)
			expect(s.heatRiseMult).toBeCloseTo(0.9 ^ 5, 5)
			expect(s.overheatPenalty).toBe(10)
			expect(s.creditMult).toBeCloseTo(2, 5)
		end)
		it("uses a custom heat rise rate when given", function()
			local heat = Config.stepHeat(0, true, 1, 9)
			expect(heat).toBe(9)
		end)
	end)

	describe("research tech tree", function()
		it("lists every node root-first with valid prerequisites and integer costs", function()
			local seen: { [string]: boolean } = {}
			local count = 0
			for _, id in Config.researchOrder() do
				local node = Config.getResearchNode(id)
				expect(node.Cost % 1).toBe(0)
				if node.RequiredNode then
					expect(seen[node.RequiredNode]).toBe(true) -- prerequisite comes earlier: no cycles
				end
				seen[id] = true
				count += 1
			end
			for _ in Config.ResearchTree do
				count -= 1
			end
			expect(count).toBe(0) -- order covers the whole tree
			expect(Config.isResearchNode("ThermalVents")).toBe(true)
			expect(Config.isResearchNode("Nope")).toBe(false)
			expect(Config.isResearchNode(5)).toBe(false)
		end)
		it("derives stats from base + owned nodes (idempotent)", function()
			local base = Config.researchStats({})
			expect(base.maxHeat).toBe(Config.HEAT_MAX)
			expect(base.heatDecay).toBe(Config.HEAT_DECAY_PER_SEC)
			expect(base.maxForgeTier).toBe(Config.BASE_FORGE_MAX_TIER)
			expect(base.rebirth).toBe(false)
			local all = { ThermalVents = true, AutomatedCooling = true, AlloyBlueprints = true, SupernovaProtocol = true }
			local a = Config.researchStats(all)
			local b = Config.researchStats(all)
			expect(a.maxHeat).toBe(Config.HEAT_MAX + (Config.ResearchTree.ThermalVents.MaxHeatBonus :: number))
			expect(a.heatDecay).toBe(Config.HEAT_DECAY_PER_SEC + (Config.ResearchTree.AutomatedCooling.DecayRateBonus :: number))
			expect(a.maxForgeTier).toBe(5)
			expect(a.rebirth).toBe(true)
			expect(b.maxHeat).toBe(a.maxHeat)
		end)
		it("overheats at a custom max and decays at a custom rate", function()
			local heat, over = Config.stepHeat(140, true, 1, 15, 150)
			expect(heat).toBe(150)
			expect(over).toBe(true)
			heat = Config.stepHeat(20, false, 1, nil, nil, 10)
			expect(heat).toBe(10)
		end)
	end)
end)
