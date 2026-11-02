---
title: "Cubic versus CubicV2 and the editor-runtime flip"
tags: [research, animation, roblox, easing, track-h, claude-campaign]
date: 2026-10-25
---

# Cubic versus CubicV2 and the editor-runtime flip

**Purpose:** explain the one documented Roblox easing bug that makes an animation look different in game than in the editor, and give an audit for old clips.

## Mechanism (own words)

`Enum.PoseEasingStyle` has six values: Linear 0, Constant 1, Elastic 2, Cubic 3, Bounce 4, CubicV2 5. The reference page marks **Cubic (3) as deprecated** because its direction is reversed between the Animation Editor preview and the runtime. CubicV2 (5) is the replacement. Roblox's 2025-09-24 Clip Editor update (recorded in [C18](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/18%20Roblox%20native%20animation%20stack%202025-2026%20-%20Clip%20Editor%20Curve%20Editor%20Graphs.md)) also says Ease In/Out was fixed for CubicV2 and that previews now match the game.

So a clip authored years ago, or exported by a tool that still writes style 3, can preview one way and play the other. The fast part of each segment lands at the wrong end. On a punch, the arm explodes out of anticipation and then crawls into contact.

Community evidence: thread 2067202 ("Animation in game is different from in the editor") on a bone rig was resolved by swapping In to Out, and the poster linked it to Cubic. Older Moon tutorials recommend "Cubic InOut" widely. InOut is symmetric, so it hides the bug, which explains why many animators never noticed.

## Audit procedure

1. For each KeyframeSequence, walk `GetKeyframes()` → `GetPoses()` and sub-poses, and count poses whose `EasingStyle` is `Cubic`.
2. Any non-zero count on a gameplay clip is a defect. Change it to CubicV2 and **re-check direction** with the [direction witness](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md). Do not just swap the enum.
3. InOut keys convert without visible change. In and Out keys need a before/after sample at 25% of each segment.

## Application to Smash Universe

- SMASH's older clips (pre-Eclipse, Moon or Blender exports) are candidates. A read-only scan of saved KeyframeSequences would list affected heroes without changing anything.
- Eclipse exports: verify once which style id the module exporter writes for its curves. If Eclipse bakes dense linear keys instead, this bug cannot apply, but then motion quality depends on sample density (see [authoring FPS](11%20Authoring%20FPS%2030%20versus%2060%20and%20key%20density.md)).

## Failure checklist

- [ ] Clip contains style 3 (Cubic).
- [ ] Cubic converted to CubicV2 by enum swap only, with no direction re-check.
- [ ] Clip judged from the editor preview alone.
- [ ] "Looks weaker in game" report dismissed without checking easing style and priority.

## Sources and what was read

- Roblox reference, PoseEasingStyle: https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle. Read in full, including the Cubic deprecation message.
- DevForum (lead): https://devforum.roblox.com/t/2067202. Read.
- DevForum (lead): "Animation looks weaker in game", https://devforum.roblox.com/t/2014785. Read. That case was fixed by raising priority from Core to Action4, a different cause with the same symptom.

## Evidence limits

No clip was scanned. Whether Eclipse ever writes style 3 is unknown.

## Next exercise

Write a short read-only command-bar scan that prints, per KeyframeSequence under ServerStorage, the count of each PoseEasingStyle. Run it only when the owner authorizes a Studio read.

Related: [Track H index](INDEX.md) · [Easing direction witness](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md) · [Editor-versus-game triage](18%20Editor-versus-game%20mismatch%20triage.md)
