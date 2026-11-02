---
title: "Touch intent and simultaneous actions"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Touch intent and simultaneous actions

A touch interface must support combinations of actions, not merely show every keyboard command. A player may need to move, turn the camera and activate an ability while maintaining awareness of an opponent. Evaluate the physical gesture and information cost of that combination before deciding button placement.

For SMASH research, preserve the current action meanings and approved combat-card style. Separate button activation from camera dragging and define how a held action ends when a finger leaves the control or the interface changes. Device orientation and preferred input can change during a session, so the layout must have a coherent transition plan.

Failure cases include a camera drag triggering a nearby attack, a held charge remaining active after a finger is lost, or a close button occupying the same location as an ability on the next screen. A large decorative frame can make the actual touch target harder to predict if its visible and interactive bounds disagree.

Validate with action sequences: strafe while aiming, activate while turning, release during interruption and switch to a connected controller. Observe accidental commitments and lost inputs, not just completion time. Include different hand positions and ordinary device grip. Any proposed touch adjustment should improve intentional action without adding hidden damage, movement or targeting advantages that change the combat rules.

Research basis: [Roblox — Mobile input](https://create.roblox.com/docs/input/mobile) — preferred input and device orientation affect mobile interaction; [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Safe areas and combat control reservations](Safe%20areas%20and%20combat%20control%20reservations.md), [Input glyphs that follow actual context](Input%20glyphs%20that%20follow%20actual%20context.md), [Gamepad focus across nested panels](Gamepad%20focus%20across%20nested%20panels.md)
