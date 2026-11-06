--!strict
-- Spec: Projects/Clone-Army/src/shared/UiConfig.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Ui = require(ReplicatedStorage:WaitForChild("UiConfig"))

describe("UiConfig.scaleFor", function()
	it("keeps desktop at 1", function()
		expect(Ui.scaleFor(1920, 1080)).toBe(1)
		expect(Ui.scaleFor(1000, 560)).toBe(1)
		expect(Ui.scaleFor(1024, 768)).toBe(1)
	end)
	it("shrinks phones so the virtual canvas is at least the reference size", function()
		local s = Ui.scaleFor(667, 375) -- iPhone SE landscape
		expect(s).toBeCloseTo(0.667, 3)
		expect(667 / s >= Ui.REF_WIDTH - 1e-6 and 375 / s >= Ui.REF_HEIGHT - 1e-6).toBe(true)
		expect(Ui.scaleFor(844, 390)).toBeCloseTo(390 / 560, 4)
	end)
	it("uses the tighter axis", function()
		expect(Ui.scaleFor(800, 1000)).toBeCloseTo(0.8, 4)
	end)
	it("clamps tiny or portrait screens and rejects junk", function()
		expect(Ui.scaleFor(390, 844)).toBe(0.5)
		expect(Ui.scaleFor(0, 500)).toBe(1)
		expect(Ui.scaleFor(0 / 0, 500)).toBe(1)
	end)
end)
