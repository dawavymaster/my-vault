---
title: "The R6 expressive channel budget"
tags: [research, animation, acting, r6, rig, claude-campaign, track-b]
date: 2026-10-25
---

# The R6 expressive channel budget

**Purpose:** a single reference table of what each R6 joint can *say*, its comfortable and extreme ranges, and which jobs it should not be given. Claude should consult it when converting any acting intention into keys.

## Mechanism (own words)

Feature-film animators distribute expression across dozens of controls. A rigid rig forces the same message through a few channels, so two rules matter. First, **assign each channel a job**, so the head is not doing the torso's work. Second, **amplitude must be bigger and cleaner** than on a flexible rig, because there is no small facial detail to carry nuance. The LEGO team described this as every animator choice being exposed (see [LEGO and Minecraft](06%20Faceless%20acting%20lessons%20from%20LEGO%20and%20Minecraft.md)).

## The six R6 channels (plus camera)

Angles are relative to the default rest pose. "Comfortable" means it reads as natural. "Stylised max" is acceptable for a held anime pose if the silhouette is clean. Values are original proposals; validate them on the real costume rigs, since some SMASH costumes scale joints (CopyNative133).

| Channel (Motor6D) | Primary acting job | Comfortable | Stylised max | Avoid |
|---|---|---|---|---|
| **RootJoint** (HRP→Torso): position | Weight, height, travel, crouch depth | Drop 0–0.6 studs | Drop 1.0–1.3 (deep crouch, owner tuck rule) | Vertical bob on every frame; root moving without leg support |
| **RootJoint** rotation | Spine stand-in: lean, twist, coil | Pitch ±15°, yaw ±35°, roll ±8° | Pitch +45/−25, yaw ±90 (spins handled by HRP), roll ±20 | Rolling the torso to fake a hip shift without moving the root |
| **Neck** | Attention, thought, status | Yaw ±50°, pitch −25/+20° | Yaw ±75, pitch ±35 | Head bobbing on every beat; head yaw beyond 75° (reads as broken) |
| **Shoulders** (L/R) | Gesture, guard, effort, balance | Pitch −60 to +170°, abduct 0–100° | Full circle for a windmill | Arms rotating *through* the torso; a raised arm intersecting the head |
| **Hips** (L/R) | Support, stance, stride, kick | Pitch ±45°, abduct 0–20° (owner rule: ≤20° roll in crouches) | Kick pitch to 110–130° with the torso counter-leaning | Splits; legs moving without planting logic |
| **HumanoidRootPart** (world CFrame) | Travel, facing, spins, airborne arcs | — | — | Mixing HRP travel and RootJoint offset without a reason, which causes double motion |
| **Camera** | What the audience sees; framing and status | — | — | Using camera shake to hide weak body motion |

## Division of labour rules

1. **Head = thought.** It moves first on a decision (see [decision beat](02%20Thinking%20before%20moving%20the%20readable%20decision%20beat.md)) and holds still when the character is certain.
2. **Torso = intention and weight.** Lean toward what you want, away from what you fear. Twist to load force.
3. **Arms = gesture and effort.** One expressive arm at a time. Two arms gesturing symmetrically is "twinning" and looks dead (see [silhouette](08%20Silhouette%20and%20line%20of%20action%20with%20rigid%20blocks.md)).
4. **Root height = energy.** Lower means ready, heavy or tired. Higher means proud or light.
5. **Legs = support truth.** Their job is to explain why the body does not fall. They are not an expressive channel unless the move is a kick or a step.

## Amplitude ladder (how big for which shot)

| Shot scale | Minimum readable rotation change for a beat |
|---|---|
| Wide (full arena, body at 10–15% of frame height) | Torso 15°+, arm 45°+, root travel 1 stud+ |
| Medium (knees up) | Torso 8°+, arm 25°+, head 15°+ |
| Close (chest up) | Head 6–10°, torso 4°+. Small moves read here, so keep the drift small too |

## Failure checklist

- [ ] Each channel has one job in each beat.
- [ ] No channel moves on every beat. Stillness is a choice.
- [ ] The amplitude matches the shot scale. Tiny moves in wide shots are invisible, and huge moves in close-ups look frantic.
- [ ] Neck and shoulder values stay within stylised max, or the shot is deliberately graphic and checked.
- [ ] The legs explain support at every frame (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)).

## Sources and what was read

- Roblox Animation Editor documentation (30 fps timeline, easing, priorities): https://create.roblox.com/docs/animation/editor. Fetched.
- LEGO interview on exposed choices with rigid limbs: https://www.motionpictures.org/2014/02/how-the-lego-movie-got-its-stop-motion-look/. Fetched.
- The R6 Motor6D layout (RootJoint, Neck, Shoulders, Hips) is standard Roblox rig structure, derived from the default R6 joint C0/C1 values. No live rig was inspected in this session.

## Evidence limits

The range values are proposals that have not been tested on SMASH costumes. Inspect the actual rig in a safe copy before treating them as limits. The amplitude ladder is a heuristic and needs visual confirmation at real game resolution.

## Next exercise

Open a costume rig copy (read-only inspection, not the live game). Pose each channel to "stylised max" and screenshot it front and side. Mark where blocks intersect badly, and update this table with measured limits per costume family.

Related: [Track B index](INDEX.md) · [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md) · [Faceless acting](06%20Faceless%20acting%20lessons%20from%20LEGO%20and%20Minecraft.md) · [R6 crouches and kicks owner standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
