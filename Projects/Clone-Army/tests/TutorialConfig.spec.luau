--!strict
-- Spec: Projects/Clone-Army/src/shared/TutorialConfig.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Tutorial = require(ReplicatedStorage:WaitForChild("TutorialConfig"))

local function state(over: { [string]: any }): Tutorial.State
	local s: { [string]: any } = { clones = 0, zone = 1, wallsBroken = 0, rebirths = 0, pets = 0, openedPets = false }
	for k, v in over do
		s[k] = v
	end
	return s :: any
end

describe("TutorialConfig", function()
	it("walks the steps in order", function()
		expect(Tutorial.currentStep(state({}))).toBe(1)
		expect(Tutorial.currentStep(state({ clones = 10 }))).toBe(2)
		expect(Tutorial.currentStep(state({ clones = 3, wallsBroken = 1 }))).toBe(3)
		expect(Tutorial.currentStep(state({ wallsBroken = 5, pets = 1 }))).toBe(4)
		expect(Tutorial.currentStep(state({ wallsBroken = 6, pets = 1, openedPets = true }))).toBe(5)
	end)
	it("skips what a returning player already did", function()
		expect(Tutorial.currentStep(state({ zone = 2, pets = 3, openedPets = true }))).toBe(5)
		expect(Tutorial.currentStep(state({ zone = 3 }))).toBe(3)
	end)
	it("is complete after any rebirth", function()
		expect(Tutorial.currentStep(state({ rebirths = 1 }))).toBe(0)
	end)
	it("has text for every step", function()
		expect(Tutorial.STEP_COUNT).toBe(5)
		for _, step in Tutorial.STEPS do
			expect(#step.text > 0).toBe(true)
		end
	end)
end)
