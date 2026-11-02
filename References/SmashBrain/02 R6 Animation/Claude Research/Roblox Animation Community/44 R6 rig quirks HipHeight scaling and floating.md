---
title: "R6 rig quirks: HipHeight, scaling and floating"
tags: [research, animation, roblox, r6, rig, track-h, claude-campaign]
date: 2026-10-25
---

# R6 rig quirks: HipHeight, scaling and floating

**Purpose:** explain why animations sink, float or drag the whole model on R6 and custom R6-like rigs, using official formulas and community fixes.

## Mechanism (own words)

Official:
- R6 requires the `Head` attached to a part named `Torso`, or the Humanoid dies immediately. Removing the Neck also kills the character.
- **HipHeight on R6 is a relative offset.** Character height = `LeftLeg.Size.Y + 0.5 × RootPart.Size.Y + HipHeight`. On R15 it is the distance from the ground to the root's bottom. Using R15 intuition on R6 gives wrong heights.
- `KeyframeSequence.AuthoredHipHeight` records the hip height of the rig used to author the clip; a mismatch with the playing rig shifts poses vertically.
- For custom rigs, the part meant to stay still must be the **AssemblyRootPart**; PrimaryPart does not set it.

Community cases:
| Case | Cause | Fix |
|---|---|---|
| Custom 7-part zombie floats when bending in game, fine in editor (2810812) | Humanoid automatic scaling | `Humanoid.AutomaticScalingEnabled = false`, or use an AnimationController |
| Custom rig sinks into the ground on a jump animation (1748447) | Root Motor6D placed in the wrong part compared with a standard rig | Match the standard joint layout |
| Torso moves the entire model (467401) | The torso was the assembly root, or the root was unanchored in the editor vs game | Make HRP the root; editor anchors it, game doesn't |
| R6 textures look crushed (4549781, 2026) | R6 character texture limits on accessories and heads | Community "R6 Character Quality Fix" (lead) |
| "Futureproof R6" (3840053) | Set RigType R15 on an R6 StarterCharacter with HipHeight 2 | Clothing, seats and tools then need workarounds; a hack, not a plan |

Under AJU (2026), Motor6Ds become constraints; a community "Animation Constraint Replacer" (4657616) converts them back on spawn, with an `AnimationConstraintsReplaced` attribute to avoid races. Treat it as a lead; Roblox targets forced migration by end of 2026.

## Application to Smash Universe

- SMASH heroes are all the same blocky R6 body (owner rule, 2026-10-24). Author all clips on a rig with identical part sizes and HipHeight; record AuthoredHipHeight in the brief.
- Skins with 3D parts (belts, gauntlets) must not change the rig's part sizes, or HipHeight math and contacts shift.

## Failure checklist

- [ ] Clip authored on a rig with different leg size or HipHeight.
- [ ] AutomaticScalingEnabled left on for custom NPC rigs.
- [ ] HRP not the assembly root.
- [ ] R15 HipHeight intuition applied to R6.
- [ ] AJU-dependent scripts not audited.

## Sources and what was read

- Roblox Humanoid reference (R6 rules, HipHeight): https://create.roblox.com/docs/reference/engine/classes/Humanoid. Read relevant sections.
- Roblox KeyframeSequence reference (AuthoredHipHeight): https://create.roblox.com/docs/reference/engine/classes/KeyframeSequence. Read.
- Roblox Animation Editor (assembly root note): https://create.roblox.com/docs/animation/editor. Read.
- DevForum (leads): 2810812, 1748447, 467401, 4549781, 3840053, 4657616 (https://devforum.roblox.com/t/ID). Read.

## Evidence limits

No rig was measured. SMASH's actual HipHeight values are not recorded here.

## Next exercise

Read-only: print each hero's HipHeight, leg size and AuthoredHipHeight of their main clips; flag mismatches.

Related: [Track H index](INDEX.md) · [R6 vs R15 in 2026](43%20R6%20versus%20R15%20in%202026.md) · [Editor-versus-game triage](18%20Editor-versus-game%20mismatch%20triage.md) · [A01 R6 joint map](../R6%20Combat%20Animation/01%20R6%20joint%20map%20and%20rotation%20axes.md)
