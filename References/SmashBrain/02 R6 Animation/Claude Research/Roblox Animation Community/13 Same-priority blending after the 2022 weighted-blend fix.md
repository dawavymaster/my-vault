---
title: "Same-priority blending after the 2022 weighted-blend fix"
tags: [research, animation, roblox, blending, history, track-h, claude-campaign]
date: 2026-10-25
---

# Same-priority blending after the 2022 weighted-blend fix

**Purpose:** explain why old tutorials and old combat scripts break on today's Roblox, and why the community "RbxLegacyAnimationBlending" workaround is not an option for SMASH.

## Mechanism (Roblox staff announcements, own words)

Before 2021-2022, playing a second track at the **same priority** with weight 1.0 appeared to fully override the first. That was an accident of iteration order plus a weight-math bug: four same-priority tracks at weight 0.5 actually blended at 0.125, 0.125, 0.25 and 0.5.

Roblox's new animation runtime (announced 2021-06-29, finished 2022-11-01) fixed the math. Now:
- Two same-priority tracks at weight 1.0 blend **50/50**. Track A idle + Track B swing = half idle, half swing.
- The `Workspace.AnimationWeightedBlendFix` property was removed on 2022-11-01.
- `AnimationTrack.Priority` now replicates between client and server (it did not before).
- Three extra priorities (Action2, Action3, Action4) were added to replace "play-order stacking".

Roblox listed three ways to make code compliant: (1, preferred) publish the overriding clip at a higher priority; (2) manage weights in Luau so same-priority weights sum to 1, as the default Animate script does for walk/run; (3) change `Priority` at runtime, now that it replicates.

Community aftermath: a 2023 thread (2183255) reported characters looking at the camera while running because idle blended with run; the suggested fix was a boolean workspace attribute `RbxLegacyAnimationBlending = true`. Replies warned it was a backwards-compatibility shim and would eventually stop working; a 2023-2024 reply in another thread (2184134) said it may no longer work. A community module (2043839) re-implements old behaviour by setting other same-priority tracks to weight 0.001.

## Application to Smash Universe

- Do not use the legacy attribute. Treat it as gone.
- Any SMASH code that plays two full-body clips at the same priority and expects the later one to win is a latent 50/50 blend bug. Search for it before blaming the animation.
- Combat clips get explicit priorities ([per-joint rule](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md)); same-priority blending is reserved for deliberate blends such as walk↔run.

## Failure checklist

- [ ] Override relies on play order at equal priority.
- [ ] Legacy blending attribute present in Workspace.
- [ ] Old tutorial code copied without checking priorities.
- [ ] Same-priority weights intended to sum to 1 but don't.

## Sources and what was read

- Roblox staff announcement: "Animation Engine - Runtime Changes and Fixes", https://devforum.roblox.com/t/1320674. First post read in full.
- Roblox staff announcement: "New Animation Runtime Rollout - Upcoming Property Removal", https://devforum.roblox.com/t/2018704. Read.
- DevForum (leads): 2183255 (https://devforum.roblox.com/t/2183255), 2184134 (https://devforum.roblox.com/t/2184134), 2043839 (https://devforum.roblox.com/t/2043839). Read.

## Evidence limits

Whether the legacy attribute still has any effect in 2026 is unverified (and irrelevant if it is never used).

## Next exercise

Grep SMASH animation-playing code (read-only) for consecutive `:Play()` calls on tracks without explicit priority and list them.

Related: [Track H index](INDEX.md) · [Per-joint priority](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md) · [Suppress with tiny weight](15%20Suppress%20with%20tiny%20weight%20instead%20of%20Stop.md) · [Default Animate internals](26%20Default%20Animate%20script%20internals.md)
