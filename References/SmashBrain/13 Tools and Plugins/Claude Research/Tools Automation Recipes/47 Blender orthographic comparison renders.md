---
title: "Blender orthographic comparison renders"
tags: [tools, blender, render, comparison, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Blender orthographic comparison renders

## Purpose
Turn "does the model match the reference?" into images placed side by side at the same scale and angle, with a numeric overlap score where silhouettes allow one. The owner rejected skins on 2026-10-25 as too simple. Comparison sheets make the gap visible before the owner sees it.

## Mechanism
Two existing local tools already do this:
- **`Skins327/_lib/render.py`:**
  - renders review images of the skin pieces on a textured R6 proxy (shirt and pants applied with the classic template UVs, plus the head mesh proxy);
  - uses Cycles on CPU, 40 samples, denoise and the Standard view transform;
  - a fixed four-light rig;
  - named shots: front, threequarter, back, side, `target_20studs` (gameplay distance), head, chest and low_back.
- **`Skins327/_lib/compare.py`:** pastes the owner's reference next to the candidate renders at a shared height, with labels. Output: `<v>_side_by_side_reference.png`.
- **`SmashProductionToolkit/scripts/capture_review.py` and `reference_compare.py`:** silhouette captures through named cameras, mask overlap, landmark error and overlay diagnostics. Both require matching image-bound camera receipts.

## Orthographic variant (for proportion checks)
Perspective shots flatter proportions. For R6 width and height checks, add orthographic cameras:
```python
import bpy, math
from mathutils import Vector
def ortho_cam(name, loc, target, scale):
    cd = bpy.data.cameras.new(name); cd.type = "ORTHO"; cd.ortho_scale = scale
    ob = bpy.data.objects.new(name, cd); bpy.context.scene.collection.objects.link(ob)
    ob.location = loc; ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return ob
sc = bpy.context.scene
for name, loc in {"O_front": (0, 20, 3), "O_side": (20, 0, 3), "O_back": (0, -20, 3)}.items():
    sc.camera = ortho_cam(name, loc, (0, 0, 3), 7.0)   # 7 studs tall frame: R6 is 5 tall + margin
    sc.render.resolution_x, sc.render.resolution_y = 700, 700  # 100 px per stud
    sc.render.filepath = f"//renders/{name}.png"
    bpy.ops.render.render(write_still=True)
```
At 100 px per stud, a 2-stud torso should measure 200 px wide. Measure it in the PIL sheet ([57](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md)).

Front faces the +Y camera here because the render proxy uses Blender +Y as the character's front. Confirm against `render.py`'s 'front' shot (azimuth 0, which places the camera at +Y).

## Engine choice
- **Workbench (flat or studio lighting):** silhouettes and proportions. Fast and deterministic.
- **Cycles CPU (as in render.py):** material and shading review.
- **EEVEE:** fast preview. Its engine id changed across versions, so read it ([50](50%20Blender%20version%20and%20API%20drift%20gate.md)).

## Applying it to SMASH
Use the standard review packet for every skin pass:
1. Reference next to front, three-quarter, back and side renders (`compare.py`).
2. Three orthographic shots for proportions.
3. A `target_20studs` gameplay-distance shot for readability.
4. Studio captures after import ([10](10%20screen_capture%20verification%20loop.md)), to catch import or material differences.

Review per the [E track rubric](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md) and [F25 side-by-side method](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/25%20Side-by-side%20comparison%20method.md).

## Failure checklist
- Reference and candidate at different heights or crops.
- Perspective used to judge proportions.
- Different lighting between passes.
- Judging only the front.
- Treating mask overlap as aesthetic acceptance. The toolkit's README says it isn't.
- Renders of the proxy taken as Studio truth: always capture in Studio too.

## Sources
- `Blender/Skins327/_lib/render.py` and `compare.py` (local, read in full, 2026-10-25).
- SmashProductionToolkit README (`Blender/SmashProductionToolkit/README.md`): the tool table and its "does not establish" column.
- Blender camera API (`type = 'ORTHO'`, `ortho_scale`): general knowledge, consistent with the bundled docs.

## Evidence limits
The ortho snippet hasn't been run. The front-axis convention needs confirming against `render.py`'s camera maths (azimuth 0 places the camera at +Y).

## Next exercise
Add the three ortho shots to one skin's render pass. Measure the torso width in pixels on the sheet, and confirm 200 px ± 2.

Related: [Track P index](INDEX.md) · [48 turntable](48%20Turntable%20and%20silhouette%20renders.md) · [57 PIL sheets](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md) · [F25](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/25%20Side-by-side%20comparison%20method.md)
