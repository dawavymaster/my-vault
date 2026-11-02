---
title: Automated bake and composite pipeline
tags: [research, claude-campaign, track-o, blender, python, baking, texturing, automation]
date: 2026-10-25
---
# Automated bake and composite pipeline

## Purpose
Script the Valve-style light-baked colour map ([Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md)) so any UV'd SMASH prop gets a consistent hand-painted base in minutes, ready for manual graphic shapes.

## Mechanism
Blender's Cycles baker writes into the active Image Texture node of each material. Bake types needed: Ambient Occlusion; Diffuse with only Direct lighting (no Color) under simple lights for the form-light map; Emit for a gradient. Margin (padding) is set per bake. The composite can be done in Python with Pillow (installed on the owner's machine with the toolkit's Python), avoiding Blender's compositor setup.

Blend modes used by Valve's recipe: multiply (AO), screen (clamp the light map's darks), soft light (light map over base), overlay (colour detail). They are simple per-pixel formulas.

## Application to Smash Universe
Draft (untested). Blender part, run headless on a copy of the prop file:

```python
import bpy

def bake_maps(obj, out_dir, size=512, margin=8, samples=64):
    scn = bpy.context.scene
    scn.render.engine = 'CYCLES'          # read the enum if this raises; see MCP guidance
    scn.cycles.samples = samples
    img_names = {}
    for kind in ('AO', 'LIGHT', 'GRAD'):
        img = bpy.data.images.new(f"{obj.name}_{kind}", size, size)
        img_names[kind] = img
    mat = obj.active_material
    nt = mat.node_tree
    node = nt.nodes.new('ShaderNodeTexImage')
    nt.nodes.active = node
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    b = scn.render.bake
    b.margin = margin
    # 1 AO
    node.image = img_names['AO']; bpy.ops.object.bake(type='AO')
    # 2 form light: lights must already exist (2-3 points above-front/side, shadows off)
    b.use_pass_direct, b.use_pass_indirect, b.use_pass_color = True, False, False
    node.image = img_names['LIGHT']; bpy.ops.object.bake(type='DIFFUSE')
    # 3 gradient: temporarily swap to an emission material driven by a Generated-coord gradient (not shown)
    for k, img in img_names.items():
        img.filepath_raw = f"{out_dir}/{obj.name}_{k}.png"; img.file_format = 'PNG'; img.save()
    nt.nodes.remove(node)
```

Composite with Pillow (outside Blender, `python -I`):

```python
from PIL import Image, ImageChops

def soft_light(a, b):   # Pillow has ImageChops.soft_light in recent versions
    return ImageChops.soft_light(a, b)

def composite(base_png, ao_png, light_png, out_png, ao_amt=0.8, clamp_grey=90, clamp_amt=0.85):
    base = Image.open(base_png).convert("RGB")
    ao = Image.open(ao_png).convert("RGB").resize(base.size)
    light = Image.open(light_png).convert("RGB").resize(base.size)
    ao_mul = Image.blend(base, ImageChops.multiply(base, ao), ao_amt)
    grey = Image.new("RGB", base.size, (clamp_grey,) * 3)
    light_cl = Image.blend(light, ImageChops.screen(light, grey), clamp_amt)
    out = soft_light(ao_mul, light_cl)
    out.save(out_png)
```

Then add flat graphic shapes (stripes, star, emblem silhouettes; no text) as masked layers in Figma or Pillow, and a final saturation and value-gradient check.

Rules: AO and light bakes contain no cast shadows (moving props); margin per padding table; base colour is a flat-colour bake (Emit or Diffuse Color only) of the material IDs; outputs named `<Asset>_Color.png` for reimport suffix detection.

## Failure checklist
- [ ] Bake wrote into the wrong image (active node not set).
- [ ] Shadows enabled on bake lights.
- [ ] Composite blew saturated colours to 255.
- [ ] Bakes left in the source `.blend` (run on a copy).
- [ ] Gradient direction not set from the prop's focal end.

## Sources
- [official] Blender manual, Render Baking, https://docs.blender.org/manual/en/latest/render/cycles/baking.html (bundled copy). Read: setup, types, influence toggles, margin.
- [official] Blender API, bpy.ops.object.bake and BakeSettings (bundled). Consulted for names.
- [official] Valve, Dota 2 Color Texture Light Baking, https://help.steampowered.com/en/faqs/view/60E5-5E13-712C-5315. Read in full.
- [official] Pillow ImageChops (multiply, screen, soft_light). Background knowledge; `soft_light` availability depends on the Pillow version and was not checked on the owner's machine.

## Evidence limits
The Blender bake script is an untested draft; bake setting names (use_pass_direct etc.) follow the bundled API and the render engine enum may differ by Blender version. The Pillow composite logic was run on 8 x 8 synthetic images with the owner's Python (Pillow 12.3.0, `ImageChops.soft_light` present): a red base (180, 40, 40) with white AO and mid-grey light gave (195, 49, 49); full black AO gave (44, 10, 10); white light gave (232, 73, 73). So AO darkens and light brightens as intended, and an all-black AO region at 80% is very dark, which is why real AO maps should be checked for crushed blacks. Test script: `scratchpad/comp_test.py` (session scratch, not kept in the vault).

## Next exercise
Run the bake on a beveled test cube and the composite on its outputs; inspect the PNGs; fix errors and record the working versions here.

Related: [Track O index](INDEX.md) · [Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md) · [Normal and AO baking in Blender](40%20Normal%20and%20AO%20baking%20in%20Blender.md) · [Edge padding and mip bleeding](32%20Edge%20padding%20and%20mip%20bleeding.md)
