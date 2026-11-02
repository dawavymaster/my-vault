---
title: "Input buffering and unintended commitments"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Input buffering and unintended commitments

Input buffering can help players act smoothly after recovery, but it can also execute an intention that is no longer valid. Design the buffer around the action and context rather than treating every button press as a command that must eventually run. A player pressing an ability while a menu closes may only be trying to dismiss the menu.

For SMASH research, define which actions are eligible to wait, when a pending request expires and what events cancel it. Death, hero change, round transition and cinematic entry should be examined explicitly. Preserve current controls and do not introduce RMB abilities through a new generic binding scheme.

Failure cases include a delayed G triggering after the player has turned away, a charge release firing immediately on respawn, or a held touch button generating several activations. A buffer can also mask an input rejection bug by eventually succeeding under unrelated conditions.

Validate with event sequences rather than a single ideal press: press during recovery, release before acceptance, switch devices, open a permitted overlay and lose the target. Record the original intention and the resulting commitment. The desired proposal should improve predictable responsiveness while preserving the player's ability to change their mind when the relevant game state changes.

Research basis: [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled; [Roblox — Mobile input](https://create.roblox.com/docs/input/mobile) — preferred input and device orientation affect mobile interaction. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Attack timelines as an evidence table](Attack%20timelines%20as%20an%20evidence%20table.md), [Target selection during crowded fights](Target%20selection%20during%20crowded%20fights.md), [Cooldown clarity after rejected actions](Cooldown%20clarity%20after%20rejected%20actions.md)
