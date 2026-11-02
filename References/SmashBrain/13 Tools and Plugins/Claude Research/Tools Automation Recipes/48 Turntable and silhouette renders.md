---
title: "Turntable and silhouette renders"
tags: [tools, blender, render, silhouette, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Turntable and silhouette renders

## Purpose
Two review renders that catch problems the four standard views miss:
- a **turntable** (12 or more angles) shows bulges, gaps and backface issues between the canonical views;
- a **black silhouette** shows whether a skin reads as its hero at a glance (track E's primary-read test).

## Mechanism
- **Turntable:** rotate the camera around the subject at a fixed elevation and distance, rendering one still per step. Assemble the stills with the [contact sheet](59%20Capture%20change%20detection%20and%20contact%20sheets.md) rather than encoding a video. ffmpeg isn't installed here, and stills are easier to inspect frame by frame.
- **Silhouette:** override every material with flat black emission on a white world, or use Workbench flat lighting with an object colour of black. The render then shows only the outline.

## Recipe
```python
import bpy, math
from mathutils import Vector
sc = bpy.context.scene
cam = sc.camera
target, dist, elev, steps = Vector((0, 0, 3.0)), 15.0, math.radians(8), 12
# silhouette mode: Workbench flat + single black colour (read engine ids, see note 50)
try:
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light = "FLAT"; sh.color_type = "SINGLE"; sh.single_color = (0, 0, 0)
    sc.world.color = (1, 1, 1)
except (TypeError, AttributeError) as e:
    print("silhouette setup failed:", e)
for i in range(steps):
    a = 2 * math.pi * i / steps
    cam.location = target + Vector((math.sin(a) * math.cos(elev), math.cos(a) * math.cos(elev), math.sin(elev))) * dist
    cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = f"//renders/sil_{i:02d}.png"
    bpy.ops.render.render(write_still=True)
```
For a shaded turntable, keep the review engine (Cycles as in `render.py`) and skip the silhouette block.

## Applying it to SMASH
- **Silhouette test per skin:**
  - Put the 12 silhouettes next to the base hero's silhouettes.
  - A skin should keep the hero's primary read: Superman's cape and stance, Batman's ears and cape.
  - It should add one distinctive shape: for example, the Prime glow halo becomes a shape only if it is geometry; a particle glow doesn't show in silhouette.
- **Turntable for 3D pieces:** check plate edges for gaps against the body proxy at 30° steps. Gaps usually show between the front and side views.
- **Gameplay check:** after the turntable, render the 20-stud `target` shot. Silhouettes at that size show what survives at play distance.

## Failure checklist
- The world colour set but not used in Workbench, so the background isn't white. Check that `shading.background_type` is set to world or viewport, depending on the version.
- Particle or VFX glow expected in a silhouette. Silhouettes show geometry only.
- Uneven steps. Use `2π·i/steps`.
- Judging a turntable as a video when stills are available.

## Sources
- Blender scene and display API names (`display.shading.light`, `color_type`, `single_color`): general knowledge of Blender 4.x, not re-read in the bundled docs today.
- `render.py` (local): the camera orbit maths reused here (azimuth and elevation orbit with `to_track_quat('-Z','Y')`).
- [E track silhouette notes](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md).

## Evidence limits
Not run. The Workbench background behaviour varies by version and needs a first-run check.

## Next exercise
Render 12 silhouettes of base Superman and of KingdomComeSuperman327, then build a two-row contact sheet. Write one sentence on what reads differently.

Related: [Track P index](INDEX.md) · [47 comparison renders](47%20Blender%20orthographic%20comparison%20renders.md) · [59 contact sheets](59%20Capture%20change%20detection%20and%20contact%20sheets.md) · [E primary read](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md)
