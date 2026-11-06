--!strict
-- Spec: Projects/Clone-Army/src/shared/PetConfig.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))

describe("PetConfig", function()
	describe("weights", function()
		it("sum to 100", function()
			local sum = 0
			for _, r in Pet.order() do
				sum += Pet.get(r).weight
			end
			expect(sum).toBe(Pet.TOTAL_WEIGHT)
		end)
		it("map unit values to rarities at the boundaries", function()
			expect(Pet.rollFromUnit(0)).toBe("Common")
			expect(Pet.rollFromUnit(0.5999)).toBe("Common")
			expect(Pet.rollFromUnit(0.6)).toBe("Uncommon")
			expect(Pet.rollFromUnit(0.85)).toBe("Rare")
			expect(Pet.rollFromUnit(0.95)).toBe("Epic")
			expect(Pet.rollFromUnit(0.995)).toBe("Legendary")
			expect(Pet.rollFromUnit(1)).toBe("Legendary")
		end)
		it("match the shown odds over 100k seeded rolls (within 0.5 points)", function()
			local rng = Random.new(777)
			local counts: { [string]: number } = {}
			local n = 100_000
			for _ = 1, n do
				local r = Pet.roll(rng)
				counts[r] = (counts[r] or 0) + 1
			end
			for _, r in Pet.order() do
				expect(math.abs((counts[r] or 0) / n * 100 - Pet.get(r).weight) < 0.5).toBe(true)
			end
		end)
	end)

	describe("costs and bonuses", function()
		it("scale per zone", function()
			expect(Pet.eggCost(1)).toBe(100)
			expect(Pet.eggCost(2)).toBe(800)
			expect(Pet.petBonus(1, "Rare")).toBeCloseTo(0.4, 5)
			expect(Pet.petBonus(2, "Rare")).toBeCloseTo(1.2, 5)
			expect(Pet.petBonus(1, "Nope" :: any)).toBe(0)
		end)
		it("format names and bonus text", function()
			expect(Pet.petName("Backyard", "Rare")).toBe("Backyard Fox")
			expect(Pet.bonusText(0.05)).toBe("+5%")
			expect(Pet.bonusText(36)).toBe("+3.6K%")
		end)
	end)

	describe("lucky eggs and exclusive", function()
		it("triples Rare+ and keeps the total at 100", function()
			local sum = 0
			for _, r in Pet.order() do
				sum += Pet.weight(r, true)
			end
			expect(sum).toBeCloseTo(100, 5)
			expect(Pet.weight("Rare", true)).toBe(30)
			expect(Pet.weight("Common", true)).toBe(30)
			expect(Pet.weight("Uncommon", true)).toBe(25)
			expect(Pet.weight("Legendary", false)).toBe(0.5)
			expect(Pet.rollFromUnit(0.31, true)).toBe("Uncommon")
			expect(Pet.rollFromUnit(0.29, true)).toBe("Common")
			expect(Pet.oddsText(true)).toBe("Common 30% · Uncommon 25% · Rare 30% · Epic 13.5% · Legendary 1.5%")
		end)
		it("never rolls the shop-only Exclusive", function()
			expect(Pet.isRarity("Exclusive")).toBe(true)
			expect(Pet.weight("Exclusive", true)).toBe(0)
			local rng = Random.new(5)
			for _ = 1, 20_000 do
				expect(Pet.roll(rng, true) ~= "Exclusive").toBe(true)
			end
			expect(Pet.petBonus(1, "Exclusive")).toBe(6)
		end)
	end)

	describe("vault", function()
		it("incubates 60 s per zone", function()
			expect(Pet.hatchSeconds(1)).toBe(60)
			expect(Pet.hatchSeconds(8)).toBe(480)
			expect(Pet.hatchSeconds(0)).toBe(60)
			expect(Pet.VAULT_SLOTS).toBe(3)
		end)
	end)

	describe("slots", function()
		it("start at 3, +1 per 5 rebirths, max 8", function()
			expect(Pet.equipSlots(0)).toBe(3)
			expect(Pet.equipSlots(4)).toBe(3)
			expect(Pet.equipSlots(5)).toBe(4)
			expect(Pet.equipSlots(999)).toBe(8)
			expect(Pet.equipSlots(-3)).toBe(3)
		end)
	end)

	describe("bestIds / totalBonus", function()
		it("picks the strongest pets, stable on ties", function()
			local pets = {
				a = { zone = 1, rarity = "Common" },
				b = { zone = 1, rarity = "Legendary" },
				c = { zone = 2, rarity = "Rare" },
				d = { zone = 1, rarity = "Common" },
			} :: { [string]: any }
			local best = Pet.bestIds(pets, 3)
			expect(#best).toBe(3)
			expect(best[1]).toBe("b")
			expect(best[2]).toBe("c")
			expect(best[3]).toBe("a")
			expect(#Pet.bestIds(pets, 10)).toBe(4)
			expect(Pet.totalBonus(pets, { "b", "c", "zzz" })).toBeCloseTo(5.2, 5)
		end)
	end)

	describe("isRarity / oddsText", function()
		it("validates and lists odds", function()
			expect(Pet.isRarity("Epic")).toBe(true)
			expect(Pet.isRarity("epic")).toBe(false)
			expect(Pet.isRarity(5)).toBe(false)
			expect(Pet.oddsText()).toBe("Common 60% · Uncommon 25% · Rare 10% · Epic 4.5% · Legendary 0.5%")
		end)
	end)
end)
