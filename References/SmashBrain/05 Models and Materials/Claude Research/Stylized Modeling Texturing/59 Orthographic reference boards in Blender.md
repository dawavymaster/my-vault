---
title: Orthographic reference boards in Blender
tags: [research, claude-campaign, track-o, reference, blender, python, empties]
date: 2026-10-25
---
# Orthographic reference boards in Blender

## Purpose
Set up front, side and top reference images in Blender precisely and by script, so modelling against references is repeatable and the images are at the correct scale.

## Mechanism
Blender empties can display images ("image empties"). Settings (Object Data > Empty):
- **Offset X/Y**: where the object origin sits on the image (0.5, 0.5 is the centre; 0, 0 the bottom-left).
- **Depth**: Default, Front (always on top) or Back. The manual suggests Front with low opacity when modelling.
- **Side**: Both, Front or Back. Useful when you have front and back photos: each shows only from its side.
- **Show in**: Orthographic, Perspective, Only Axis Aligned. Turning off Perspective keeps references out of the way when orbiting; Only Axis Aligned shows the image only when looking straight down its axis.
- **Opacity**.

API names on the Object: `empty_display_type = 'IMAGE'`, `data` (the image), `empty_display_size`, `empty_image_offset`, `empty_image_depth`, `empty_image_side`, `show_empty_image_orthographic`, `show_empty_image_perspective`, `show_empty_image_only_axis_aligned`, `use_empty_image_alpha`, and `color[3]` for opacity.

An empty's displayed image width equals its display size times scale on the image's longer side, so scale can be set from a known real dimension.

## Application to Smash Universe
Script sketch (untested; for headless or MCP use):

```python
import bpy, math

def ref_board(path, view, target_len, px_len, img_px_w, name=None):
    """view: 'FRONT' (looks along +Y), 'SIDE' (along -X), 'TOP' (down -Z).
    target_len: studs that px_len pixels of the image should span."""
    img = bpy.data.images.load(path, check_existing=True)
    e = bpy.data.objects.new(name or ('REF_' + view), None)
    e.empty_display_type = 'IMAGE'
    e.data = img
    # display size spans the image's longer side; scale so px_len -> target_len
    longer = max(img.size[0], img.size[1])
    e.empty_display_size = target_len * longer / px_len
    e.empty_image_offset = (-0.5, -0.5)          # centre on origin
    e.empty_image_depth = 'BACK'
    e.show_empty_image_perspective = False
    e.show_empty_image_only_axis_aligned = True
    e.use_empty_image_alpha = True
    e.color[3] = 0.5
    rot = {'FRONT': (math.pi/2, 0, 0), 'SIDE': (math.pi/2, 0, -math.pi/2), 'TOP': (0, 0, 0)}[view]
    e.rotation_euler = rot
    bpy.context.scene.collection.objects.link(e)
    return e
```

Notes:
- Crop each reference to the object first, so the measured pixel length is clean; record the crop in the receipt.
- Align a shared landmark (the grip centre for weapons) to the origin in every view by adjusting the offset.
- Put boards in a collection named `REF` excluded from render and export; the exporter's `use_selection=True` plus object types {'MESH'} also keeps empties out.
- Perspective references (comic panels) can't be placed as true orthographic boards; use them only for silhouette and style, or estimate a camera with fSpy (installed with the toolkit) when the image has usable parallel lines.

## Failure checklist
- [ ] Reference scaled by eye.
- [ ] Boards exported in the FBX.
- [ ] A perspective panel used as if orthographic.
- [ ] Front and side boards not sharing a landmark at the same height.
- [ ] Boards visible in perspective, cluttering review renders.

## Sources
- [official] Blender manual, Empties (Image), https://docs.blender.org/manual/en/latest/modeling/empties.html (bundled copy). Read.
- [official] Blender API, bpy.types.Object empty image properties (bundled `bpy.types.Object.rst`). Checked attribute names.
- [vault] Blender/SmashProductionToolkit/README.md (fSpy installed; camera solving limits). Read.

## Evidence limits
The script was not executed (Blender off-limits for this track). Three things need a first run to confirm: the `empty_image_offset` sign convention (the manual's wording and Blender's default of -0.5 appear to disagree), whether `empty_display_size` equals the full or half length of the image's longer side, and the rotation choices. Treat as a draft and verify by measuring a known reference against a 1-stud cube.

## Next exercise
Run the function on one front and one side reference in a scratch file, screenshot the Front and Right orthographic views, and fix any sign or rotation errors in this note.

Related: [Track O index](INDEX.md) · [Reference-matching protocol for props](58%20Reference-matching%20protocol%20for%20props.md) · [Proportion ratio checks](60%20Proportion%20ratio%20checks.md) · [Match camera assumptions before changing proportions](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/02%20Match%20camera%20assumptions%20before%20changing%20proportions.md)
