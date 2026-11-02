---
title: "Recipe: ultimate camera punch-in"
tags: [research, animation, roblox, recipe, camera, ultimate, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: ultimate camera punch-in

**Purpose:** a concrete recipe for a short G-ultimate camera move on Roblox, using frame export ([route A](37%20Camera%20route%20A%20-%20frame%20export%20from%20Moon%20or%20Eclipse.md)) and the handback contract ([40](40%20Camera%20handback%20and%20safety%20rules.md)).

## Shot plan (2.0 s total, 60 fps)

| Time | Shot | Camera (relative to the attacker HRP captured at start) | FOV | Notes |
|---|---|---|---|---|
| 0.00-0.40 | Wind-up push-in | From 10 studs behind-right, 3 up → 6 studs, 2 up | 70 → 55 (ease out) | Attacker's anticipation fully visible |
| 0.40 | Cut (Constant key) | Low angle, 3 studs in front, 0.5 up, looking up | 50 | A cut, not a swoop |
| 0.40-0.90 | Charge hold | Slow 6° orbit | 50 | Moving hold, no shake |
| 0.90 | Impact | Same position | 60 for 3 frames | FOV punch; trauma shake 0.6 decaying over 0.4 s |
| 0.90-1.10 | Hitstop | Frozen | 60 | Both actors frozen 8-12 frames ([35](35%20Runtime%20slow%20motion%20and%20hitstop.md)) |
| 1.10-1.70 | Result | Pull back to 12 studs, side view | 60 → 70 | Victim knockdown readable (G only) |
| 1.70-2.00 | Handback | Blend toward the default follow position | 70 | Then CameraType Custom |

## Build steps

1. Animate attacker, victim and camera on one Eclipse timeline; FOV on its own track.
2. Export the camera as per-frame CFrames relative to the attacker HRP at frame 0; export FOV per frame.
3. Client playback: capture the anchor CFrame once; index frames by elapsed time; set Focus each frame; AutoRotate false.
4. Markers on the attacker clip drive `Cam` events (shake, punch) so camera and body stay locked.
5. Exits on Ended, death or reset all run the restore function.

## Failure checklist

- [ ] Camera multiplied by the live HRP every frame (jitters).
- [ ] Cut keyed with interpolation.
- [ ] FOV not restored.
- [ ] Shake during the charge hold (hides the pose).
- [ ] Knockdown on a non-G move.

## Sources and what was read

Assembled from notes 37, 40, 41, 35, 03 (DevForum 1181691, 3630207, 476330, 2184881; Roblox Camera docs) and [A06 trauma shake](../R6%20Combat%20Animation/06%20Camera%20shake%20with%20a%20trauma%20model.md).

## Evidence limits

Untested shot plan; durations must fit the hero's G design and the owner's cutscene direction rules.

## Next exercise

Make an animatic (stills at each row) from the gameplay camera and the planned shots; review before any animation.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [J cinematography track](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
