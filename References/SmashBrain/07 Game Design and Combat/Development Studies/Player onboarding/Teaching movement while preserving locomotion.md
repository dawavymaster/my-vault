---
title: "Teaching movement while preserving locomotion"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Teaching movement while preserving locomotion

Movement instruction should reveal the controls already approved for the game. A tutorial is not the place to change the character's gait, camera ownership or facing behavior to make a demonstration easier. Teach the difference between moving, turning the camera and sprinting through an immediate, understandable task.

For SMASH, preserve approved locomotion and the owner's normal camera expectations. A proposed lesson can ask the player to reach a nearby visible point while keeping a landmark in view. Use current input bindings and platform-specific hints, and verify hero exceptions before describing them. Avoid promising identical movement across every character.

Failure cases include a tutorial camera rotating automatically so players never learn to orient themselves, a prompt describing an obsolete control, or a long obstacle route turning a basic lesson into a precision challenge. A novice may appear unable to move when the real issue is that an overlay still owns input.

Validate movement and camera understanding separately. Ask the player to approach, turn toward a second landmark and return without repeating the exact instruction. Include touch and controller contexts, then inspect whether the hint changes correctly. Record accidental inputs and loss of orientation. Any finding about movement feel should become a separate scoped proposal, preserving the current animation baseline rather than quietly replacing it inside onboarding.

Research basis: [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled; [Roblox — Mobile input](https://create.roblox.com/docs/input/mobile) — preferred input and device orientation affect mobile interaction. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Player onboarding index](INDEX.md), [Choosing a first hero without overload](Choosing%20a%20first%20hero%20without%20overload.md), [Contextual Q movement instruction](Contextual%20Q%20movement%20instruction.md), [Accessibility choices before overload](Accessibility%20choices%20before%20overload.md)
