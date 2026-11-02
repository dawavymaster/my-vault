---
title: "Critique pattern: robotic, linear, stiff"
tags: [research, animation, roblox, critique, easing, track-h, claude-campaign]
date: 2026-10-25
---

# Critique pattern: robotic, linear, stiff

**Purpose:** unpack the second most common Roblox critique into its separate causes, because "add easing" alone rarely fixes it.

## Evidence (own words, leads)

| Thread | Said |
|---|---|
| 1322282 | "Too much linear"; use Cubic or Quart InOut for general movement; press 7 to edit easing |
| 1502126 | "All linear, you need easing styles"; another animator prefers linear for control |
| 1835722 | "Like a robot: torso not moving, only arms"; "the body goes up and down when walking" |
| 747224 | Roll looks stiff; move the arms and bend the torso more |
| 1485842 | "A little robotic, out of life"; lean back to show the charge, then attack |
| 515380 | Golem idle "dull"; add head look-around and hand sway; more motion at hands, feet and joints |
| 3091970 | Scripter's first clip "too linear, no life"; tried easing and spacing without success |
| 1053791 | Third punch looked stiff |

## Mechanism (own words)

"Robotic" has at least four distinct causes, and beginners usually have all four:
1. **Spacing**: constant speed between two keys (linear or one symmetric ease per segment). Fix: [eased or clustered spacing](06%20Linear%20keys%20as%20hand-made%20easing.md).
2. **Participation**: only the acting limb moves. Fix: torso, hips and head contribute to every action.
3. **Simultaneity**: all joints start and stop together (twinning). Fix: [offsets](07%20Twinning%20and%20offset%20keys%20per%20joint.md).
4. **Dead holds**: motion stops completely between actions. Fix: moving holds (a 1-2° drift over the hold, [B10](../Acting%20Locomotion%20Cinematic%20Motion/10%20Moving%20holds%20without%20twitch.md)).

Adding easing fixes only cause 1, which is why the scripter in 3091970 reported that easing "didn't help".

## Check sequence for R6 (exact)

| Check | Pass |
|---|---|
| Every action keys RootJoint and Neck | Yes |
| Per-joint start frames differ by 1-4 frames at 60 fps around each main pose | Yes |
| No segment longer than 10 frames with constant per-frame step | Yes |
| Holds longer than 12 frames have 0.5-2° drift on at least the torso | Yes |

## Application to Smash Universe

The owner's 2026-10-25 Haymaker note ("whole-body movement, elasticity, groove") is this pattern. Run the four checks before re-keying anything.

## Failure checklist

- [ ] "Added easing" reported as the fix for stiffness.
- [ ] Torso and neck untouched in an action.
- [ ] Holds frozen completely.
- [ ] All joints share key frames.

## Sources and what was read

DevForum (leads): 1322282, 1502126, 1835722, 747224, 1485842, 515380, 3091970, 1053791 (https://devforum.roblox.com/t/ID). All replies read.

## Evidence limits

Videos were not watched; causes are inferred from the critique text.

## Next exercise

Run the four checks on the current Haymaker candidate and record which causes are present.

Related: [Track H index](INDEX.md) · [Critique library](C1%20Critique%20patterns%20library.md) · [A11 successive breaking](../R6%20Combat%20Animation/11%20Successive%20breaking%20across%20five%20joints.md) · [B12 twelve principles for R6](../Acting%20Locomotion%20Cinematic%20Motion/12%20The%20twelve%20principles%20audited%20for%20rigid%20R6.md)
