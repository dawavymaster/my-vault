---
title: "Root motion modules and HRP drift"
tags: [research, animation, roblox, root-motion, combat, track-h, claude-campaign]
date: 2026-10-25
---

# Root motion modules and HRP drift

**Purpose:** add the community's practical root-motion options to [A15](../R6%20Combat%20Animation/15%20Root%20motion%20versus%20in-place%20on%20Roblox.md), especially the "fade back to the start position" problem that appears when a clip moves the torso far from the HumanoidRootPart.

## Mechanism (own words)

Roblox animations move parts relative to the HumanoidRootPart (HRP); they never move the HRP itself. If a lunge clip carries the torso 6 studs forward, the HRP stays behind. Hitboxes tied to the HRP are in the wrong place, and when the clip fades out the body slides back to the HRP. The RootMotion module post (3843087) shows this "night and day" difference.

Community options:

| Option | How | Trade-off |
|---|---|---|
| Strip torso translation, move the HRP by script | Author in place; script moves HRP with CFrame or movers along a matching curve | Tedious; curve must match the clip |
| Body movers / constraints (LinearVelocity, AlignPosition) | Physics moves the HRP while the clip plays in place | Hard to hit exact distances |
| RootMotion module (2025, open source, strictly typed) | `StartCorrection{Whitelist, AlignHRPCFrame, MaintainVelocity}` keeps correcting the HRP CFrame to follow the animated torso; `DestroyDependencies(ReverseAllEffects, Replicate)`; `MaintainTransform(Enabled, Replicate)` keeps correcting the Transform after a fade without moving the HRP | Uses its own simple physics (no external pushback), changes physics state, AutoRotate, camera subject and limb collisions while active |
| Author keeps motion "on the root" and mimics it in script | Heavy-sword author (507636) kept foot placement on the root and planned to move the player by script | Same as option 1 |

The module's `AlignHRPCFrame` addresses a subtle bug: playing the same clip while the character looks down starts it lower; aligning to the horizontal look vector makes starts consistent. `MaintainVelocity` passes the final velocity back to Roblox so a ragdoll after the move keeps momentum instead of freezing.

## Application to Smash Universe

- Dashes, lunges and Spider-Man's jumping-spin Haymaker travel. Decide per move: physics-driven (movers) when distance should vary with collisions, root-motion correction when an exact authored path matters.
- Server hit detection must use the corrected root position, not the pre-move HRP (Track K).
- Don't adopt the module wholesale; read its source and test it in a disposable place first, per the tool-routing rules.

## Failure checklist

- [ ] Clip translates the torso far from the HRP with nothing correcting it (fade-back slide).
- [ ] Hitbox follows the HRP while the body is elsewhere.
- [ ] Root correction and a body mover both active.
- [ ] Momentum lost at the end of a dash into a launch.

## Sources and what was read

- DevForum resource (lead): "RootMotion module", https://devforum.roblox.com/t/3843087. First post read (API, FAQ, drawbacks).
- DevForum (lead): "Heavy Sword Animation", https://devforum.roblox.com/t/507636. Read.
- Roblox Motor6D/Animator docs via [A15](../R6%20Combat%20Animation/15%20Root%20motion%20versus%20in-place%20on%20Roblox.md).

## Evidence limits

The module was not inspected or run; its GitHub source was not read.

## Next exercise

Author a 4-stud lunge in place plus a matching scripted HRP curve; compare to the same lunge with torso translation and measure end-of-clip slide.

Related: [Track H index](INDEX.md) · [Dash-strike recipe](R5%20Recipe%20-%20dash%20strike%20with%20root%20motion.md) · [L6 dash-strike ledger](../R6%20Combat%20Animation/L6%20Pose%20ledger%20-%20dash-strike.md) · [Paired takedowns](32%20Paired%20takedown%20animations%20in%20practice.md)
