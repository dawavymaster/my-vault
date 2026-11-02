---
title: "Authoring FPS 30 versus 60 and key density"
tags: [research, animation, roblox, fps, export, track-h, claude-campaign]
date: 2026-10-25
---

# Authoring FPS 30 versus 60 and key density

**Purpose:** answer the recurring "do you animate at 30 or 60 fps?" question for Roblox, with the community's practical fix and the official runtime facts.

## Mechanism (own words)

- The native editor defaults to 30 fps. Moon exports camera frames at 60 by default (DevForum 1181691). Eclipse and Blender let you choose.
- A 2024 thread (3193170) reports animation authored at 30 fps in Blender "feels slower/floatier" in Studio, while 60 fps looks like the Blender viewport but doubles the keying work. The accepted answer, from the author of a widely used Blender plugin: **animate at 30, then scale all keys by 2 and switch the scene to 60 before export.** Time is preserved; the export is sampled twice as densely.
- Why 30 fps exports can look floaty: if the exporter bakes one key per frame with linear interpolation, the runtime renders at 60+ fps and linearly fills between 30 Hz samples. Fast arcs lose their peak spacing and cut corners.
- Roblox staff (2021 runtime announcement): dense, uniformly sampled, linear keyframe animations (all catalog animations are like this) are stored in memory as quaternions, using about 40% of the previous memory, with a target near 22%. Dense baked data is the engine's preferred case, not a cost problem.
- A physics-baking plugin (Simulation Baker, 2026) notes that 24 Hz usually looks smooth and "higher isn't always better" for settling debris. That is for slow physical motion, not strikes.

## Recommended contract for SMASH

| Content | Authoring FPS | Export density |
|---|---|---|
| M1, X/C/V, G strikes | 60 | Every frame if baked |
| Idles, loops | 30 or 60 | Curves acceptable |
| Camera | 60 | Every frame (Moon/Eclipse frame export) |
| Physics props baked | 24-30 | As baked |

Always write the FPS in the brief and in the pose ledger header ([A02](../R6%20Combat%20Animation/02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md)). The Studio Mastery engineering notes found sub-frame loss and timebase discrepancies in the isolated Blender interchange test, which is another reason to state rates explicitly.

## Failure checklist

- [ ] FPS not stated in the brief or ledger.
- [ ] 30 Hz baked linear export used for a 3-frame strike.
- [ ] Keys "scaled by 2" without switching the scene rate (the clip plays at half speed).
- [ ] Frame counts copied between a 30 fps tutorial and a 60 fps project.

## Sources and what was read

- DevForum (lead): "Do you animate in 30FPS or in 60 FPS? (Blender)", https://devforum.roblox.com/t/3193170. Read in full.
- DevForum Roblox staff announcement: https://devforum.roblox.com/t/1320674. Read (memory and quaternion storage).
- DevForum (lead): "Camera Animations for cutscenes and gameplay", https://devforum.roblox.com/t/1181691. Read (60 fps camera export).
- DevForum resource (lead): Simulation Baker, https://devforum.roblox.com/t/4684412. Read (FAQ).
- Vault: [Studio Mastery engineering evidence](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/INDEX.md).

## Evidence limits

The "floatier at 30" explanation is an inference about baked linear export; it was not measured.

## Next exercise

Export one fast arc at 30 and 60 fps from the same source and sample the hand position at runtime every 1/60 s.

Related: [Track H index](INDEX.md) · [Linear keys as easing](06%20Linear%20keys%20as%20hand-made%20easing.md) · [Spacing grids](05%20Keyframe%20spacing%20grids%20and%20pose%20clusters.md) · [Blender routes](45%20Blender%20to%20Roblox%20animation%20routes.md)
