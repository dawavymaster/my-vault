---
title: "PoseEasingDirection is not TweenService direction"
tags: [research, animation, roblox, easing, track-h, claude-campaign]
date: 2026-10-25
---

# PoseEasingDirection is not TweenService direction

**Purpose:** stop Claude (and any helper) from assuming that "In" and "Out" on an animation keyframe mean the same thing as `Enum.EasingDirection` in TweenService. Getting this backwards silently moves the fast part of a strike to the wrong end of the segment.

## Mechanism (own words)

Roblox has two separate easing systems:

| System | Enum | Used by |
|---|---|---|
| Keyframe poses | `Enum.PoseEasingStyle` + `Enum.PoseEasingDirection` | `Pose.EasingStyle/EasingDirection` in a KeyframeSequence; Animation Editor, Moon and Eclipse exports |
| Tweens | `Enum.EasingStyle` + `Enum.EasingDirection` | `TweenInfo.new`, camera tweens, procedural CFrame tweens |

The current `PoseEasingDirection` reference page says that, for legacy reasons, the meaning of In and Out on poses is **backwards** compared with most animation tools and TweenService. In its wording, Out applies the style curve forward from the current key to the next, In applies the reversed curve, and InOut puts two curves back to back. Linear and Constant ignore direction entirely.

The Animation Editor page still describes In as "slow at the beginning, fast toward the end", which is the TweenService meaning. So two official pages disagree in plain language. A 2022 DevForum help thread (2067202) found in-game motion differing from the editor until the poster swapped In and Out. They traced it to the legacy Cubic style (see [Cubic versus CubicV2](02%20Cubic%20versus%20CubicV2%20and%20the%20editor-runtime%20flip.md)).

Practical conclusion: **never trust the label; trust a sampled witness.** The direction a pose eases is a measurable property of the exported data.

## Witness test (exact values)

1. On an offline R6 copy, key `Right Shoulder` at 0° on frame 0 and 90° (about the swing axis) on frame 30, at 30 fps.
2. Set the frame-0 key to `CubicV2`, direction `In`. Export or save.
3. Play it at runtime and read the joint's `Transform` at `TimePosition = 0.25` (25% of the segment).
4. If the angle is far below 22.5° (a cubic slow start gives about 1.4°), that label produces slow-start motion. If it is far above (a cubic fast start gives about 51.6°), it produces fast-start motion.
5. Record the result here and in the [Eclipse curves note](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20curves%20contacts%20and%20twitch%20diagnosis.md). Repeat for each authoring tool (Eclipse, Moon, native editor), because each plugin may label its own UI differently before writing `PoseEasingDirection`.

## Application to Smash Universe

- Strike segments need peak speed **at contact** ([A10](../R6%20Combat%20Animation/10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md)'s "Quad In into contact"). If the label is flipped, the fist decelerates into the target. That is the "slicing through butter" fault a DevForum critic named (see the [critique library](C1%20Critique%20patterns%20library.md)).
- Eclipse is the owner's editor. Its graph editor draws curves, so compare the drawn shape against the sampled runtime value once. Then write down which Eclipse label gives which runtime behaviour.
- Camera tweens (TweenService) and character poses must not share an "easing table" unless it says which enum each row means.

## Failure checklist

- [ ] A brief says "Quad In" without saying pose or tween enum.
- [ ] Direction chosen from memory, not from a sampled witness.
- [ ] The witness ran only in the editor preview, not at runtime.
- [ ] A curve looks right in Eclipse but the export path was never sampled.
- [ ] Legacy `Cubic` used anywhere (use `CubicV2`).

## Sources and what was read

- Roblox reference, PoseEasingDirection (creator-docs source): https://create.roblox.com/docs/reference/engine/enums/PoseEasingDirection. Read in full.
- Roblox reference, PoseEasingStyle: https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle. Read in full.
- Roblox Animation Editor, Easing section: https://create.roblox.com/docs/animation/editor. Read in full.
- DevForum (lead): "Animation in game is different from in the editor", https://devforum.roblox.com/t/2067202. First post and replies read.

## Evidence limits

The contradiction is between two official pages; neither was tested here. The sample values above are computed from the cubic formula, not measured in Studio.

## Next exercise

Run the witness for CubicV2 In, Out and InOut in the native editor and in Eclipse. Record six sampled angles and the matching UI labels.

Related: [Track H index](INDEX.md) · [Cubic versus CubicV2](02%20Cubic%20versus%20CubicV2%20and%20the%20editor-runtime%20flip.md) · [A10 easing and spacing](../R6%20Combat%20Animation/10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md) · [Curve Editor conversion](10%20Curve%20Editor%20conversion%20and%20Euler%20order.md)
