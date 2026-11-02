---
title: "Editor-versus-game mismatch triage"
tags: [research, animation, roblox, debugging, twitch, track-h, claude-campaign]
date: 2026-10-25
---

# Editor-versus-game mismatch triage

**Purpose:** a single ordered checklist for the most common Roblox animation help request, "it looks right in the editor but wrong in game", built from about 15 DevForum threads and the official docs.

## Mechanism (own words)

The editor plays a clip alone, on a rig with an anchored root, with no other tracks, at the editor's settings. The game plays it on a live humanoid among other tracks and scripts. Every mismatch comes from one of those differences. The community threads collapse into these causes:

| # | Check | Symptom | Thread evidence |
|---|---|---|---|
| 1 | Priority too low (Core) or equal to locomotion | Limbs mix with walk/idle; "weaker in game" | 2014785 (Core → Action4 fixed it), 1910609, 2653489 |
| 2 | Joint not keyed / missing track | Limb follows default animation or snaps | 53495, 1283901 |
| 3 | Legacy Cubic easing | Fast and slow parts swapped | 2067202 |
| 4 | Root/HRP setup | Whole model moves with torso; sinks or floats | 467401, 1748447 (root Motor6D in wrong part), 2810812 (AutomaticScalingEnabled) |
| 5 | Scripts writing joints | Twitch, drift; two writers on Transform/C0 | 763800 (tool Motor6D C0 math), AJU guidance |
| 6 | Tool/weld setup | Tool parts don't move in game | 2080035 (manual Motor6Ds, no AnimationController), 2036627 (WeldConstraint can't animate) |
| 7 | Load/replication | Only the local player sees it | 1346686, deprecated Humanoid:LoadAnimation |
| 8 | Speed/length | Plays too fast/slow | 1580231 (AdjustSpeed before Play), FPS mismatch |
| 9 | Retargeting/scaling | Proportions differ from authoring rig | 2014785 reply: try disabling animation retargeting |
| 10 | Avatar on the test character | Accessories hide or alter the read | 1910609: test on a default avatar |

## Order of operations

Work top to bottom and stop at the first failing check. Change one thing at a time. For each check, capture the same timestamp in editor and game. This matches the three-stage divergence method in the [Eclipse twitch note](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20curves%20contacts%20and%20twitch%20diagnosis.md): editor → export → runtime.

## Application to Smash Universe

- SMASH has many concurrent writers (locomotion pack, combat clips, pose pipelines, camera). Check 5 is the most likely SMASH-specific cause after priorities.
- AJU (2026) changes joints from Motor6D to AnimationConstraint where enabled; scripts testing `IsA("Motor6D")` stop finding joints. Add that to check 5 if AJU is on.

## Failure checklist

- [ ] Several fixes changed at once.
- [ ] Mismatch "fixed" by re-keying instead of finding the stage that diverged.
- [ ] Test done on an accessory-heavy avatar.
- [ ] Didn't confirm which script(s) write the joint.

## Sources and what was read

- DevForum help threads (leads), each first post plus replies read: 2014785, 1910609, 2653489, 53495, 1283901, 2067202, 467401, 1748447, 2810812, 763800, 2080035, 2036627, 1346686, 1580231 (URLs: https://devforum.roblox.com/t/ID).
- Roblox reference, Animator and AnimationTrack: https://create.roblox.com/docs/reference/engine/classes/Animator. Read.
- Roblox staff announcement, AJU Phase 2: https://devforum.roblox.com/t/4656414. Read.

## Evidence limits

These are self-reported fixes by forum users; most threads include no measured proof.

## Next exercise

Use this list on the next real SMASH "looks different in game" report and record which check found it.

Related: [Track H index](INDEX.md) · [Missing-track keys](08%20Missing-track%20keys%20and%20sporadic%20twitch.md) · [Per-joint priority](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md) · [R6 rig quirks](44%20R6%20rig%20quirks%20HipHeight%20scaling%20and%20floating.md) · [A29 fault tree](../R6%20Combat%20Animation/29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md)
