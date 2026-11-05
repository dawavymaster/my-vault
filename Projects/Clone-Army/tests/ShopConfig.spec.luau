--!strict
-- Spec: Projects/Clone-Army/src/shared/ShopConfig.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Shop = require(ReplicatedStorage:WaitForChild("ShopConfig"))

describe("ShopConfig", function()
	it("lists every catalog key in its order", function()
		for _, key in Shop.PASS_ORDER do
			expect(Shop.isPass(key)).toBe(true)
		end
		for _, key in Shop.PRODUCT_ORDER do
			expect(Shop.isProduct(key)).toBe(true)
		end
		expect(Shop.isPass("CoinsSmall")).toBe(false)
		expect(Shop.isProduct(5)).toBe(false)
	end)
	it("never maps id 0 to an item", function()
		expect(Shop.productForId(0)).toBe(nil)
		expect(Shop.passForId(0)).toBe(nil)
		expect(Shop.productForId(123456789)).toBe(nil)
	end)
	it("sizes coin packs by the buyer's egg cost", function()
		expect(Shop.coinPackAmount("CoinsSmall", 100)).toBe(300)
		expect(Shop.coinPackAmount("CoinsLarge", 800)).toBe(16000)
		expect(Shop.coinPackAmount("ExclusivePet", 100)).toBe(0)
		expect(Shop.coinPackAmount("CoinsSmall", -5)).toBe(0)
	end)
	it("offers nothing that touches raids", function()
		for _, key in Shop.PASS_ORDER do
			local text = string.lower(Shop.PASSES[key].name .. Shop.PASSES[key].description)
			expect(string.find(text, "raid") == nil and string.find(text, "shield") == nil).toBe(true)
		end
		for _, key in Shop.PRODUCT_ORDER do
			local text = string.lower(Shop.PRODUCTS[key].name .. Shop.PRODUCTS[key].description)
			expect(string.find(text, "raid") == nil and string.find(text, "shield") == nil).toBe(true)
		end
	end)
end)
