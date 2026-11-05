--!strict
--[[
	TutorialConfig (ReplicatedStorage)
	Onboarding steps and the pure rule that picks the current one from player state. The state
	comes from replicated attributes (Clones, Zone, WallsBroken, Rebirths, PetRarities) plus one
	client flag (pets panel opened), so returning players skip steps they already did and nothing
	new is saved.
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/TutorialConfig.spec.luau
]]

local TutorialConfig = {}

export type State = {
	clones: number,
	zone: number,
	wallsBroken: number,
	rebirths: number,
	pets: number, -- equipped pets (PetRarities entries)
	openedPets: boolean, -- pets panel opened this session
}

-- target: what to point at. "ui:<Gui>.<Button>" = pulse a button in PlayerGui;
-- "wall:<n>" = beam to zone 1 wall n.
export type Step = { text: string, ui: string?, wall: number? }

TutorialConfig.STEPS = table.freeze({
	table.freeze({ text = "Tap CLONE! (or press E) to make clones", ui = "CloneHud.CloneButton" }),
	table.freeze({ text = "Walk into the wall to smash it with your army!", wall = 1 }),
	table.freeze({ text = "Smash walls for 💰. Wall 5 drops a free 🥚 egg!", wall = 5 }),
	table.freeze({ text = "Open 🐾 PETS (P): pets boost your spawn rate", ui = "PetsUI.PetsButton" }),
	table.freeze({ text = "Beat the Backyard boss, then ♻ REBIRTH for +50% spawn!", wall = 10, ui = "RebirthUI.RebirthButton" }),
} :: { Step })

TutorialConfig.STEP_COUNT = #TutorialConfig.STEPS
TutorialConfig.FIRST_WALL_HP = 10 -- step 1 ends once you can break wall 1

-- Current step index (1..STEP_COUNT), or 0 when the tutorial is complete.
-- Any rebirth means the player has seen the whole loop.
function TutorialConfig.currentStep(s: State): number
	if s.rebirths > 0 then
		return 0
	end
	local brokeAny = s.zone > 1 or s.wallsBroken > 0
	if not brokeAny and s.clones < TutorialConfig.FIRST_WALL_HP then
		return 1
	end
	if not brokeAny then
		return 2
	end
	if s.pets == 0 then
		return 3
	end
	if not s.openedPets then
		return 4
	end
	return 5
end

return table.freeze(TutorialConfig)
