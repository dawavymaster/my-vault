---
title: Automated asset validation script
tags: [research, claude-campaign, track-o, blender, python, validation, qa]
date: 2026-10-25
---
# Automated asset validation script

## Purpose
One Blender function that checks every mesh against SMASH and Roblox rules before export, so the mechanical failures (budget, open meshes, flipped normals, bad UVs, unapplied scale, stray images) never reach Studio or the owner.

## Mechanism
Most export failures are detectable from mesh data: triangle counts, non-manifold edges, faces with zero area, UVs outside 0 to 1, multiple UV maps, multiple materials, unapplied transforms, negative scale, and embedded images. The toolkit's `blender_evidence.py` already reports evaluated mesh counts and health ([SmashProductionToolkit](../../../../Blender/SmashProductionToolkit/README.md)); this script is a narrower, export-gate version aimed at the rules in this track.

Visual quality, silhouette accuracy and style cannot be validated this way; those need renders and review.

## Application to Smash Universe
Draft (untested; read-only on the scene):

```python
import bpy, bmesh

def validate(objs=None, max_tris=10000, max_tex=1024):
    objs = objs or [o for o in bpy.context.scene.objects if o.type == 'MESH']
    report, fail = [], False
    dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        issues = []
        me = o.evaluated_get(dg).to_mesh()
        bm = bmesh.new(); bm.from_mesh(me)
        tris = sum(len(f.verts) - 2 for f in bm.faces)
        if tris > max_tris: issues.append(f"tris {tris} > {max_tris}")
        nonman = [e for e in bm.edges if not e.is_manifold]
        if nonman: issues.append(f"{len(nonman)} non-manifold edges (open or single-sided)")
        if any(f.calc_area() < 1e-8 for f in bm.faces): issues.append("zero-area faces")
        ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
        if ngons: issues.append(f"{ngons} n-gons (check shading/triangulation)")
        uvl = bm.loops.layers.uv.active
        if uvl is None:
            issues.append("no UV map")
        else:
            out = sum(1 for f in bm.faces for l in f.loops
                      if not (0.0 <= l[uvl].uv.x <= 1.0 and 0.0 <= l[uvl].uv.y <= 1.0))
            if out: issues.append(f"{out} UV loops outside 0-1")
        if len(o.data.uv_layers) > 1: issues.append(f"{len(o.data.uv_layers)} UV maps (Roblox uses one)")
        mats = [s.material for s in o.material_slots if s.material]
        if len(mats) > 1: issues.append(f"{len(mats)} materials (one per MeshPart)")
        if any(abs(s - 1.0) > 1e-4 for s in o.scale): issues.append(f"unapplied scale {tuple(round(s,3) for s in o.scale)}")
        if any(s < 0 for s in o.scale): issues.append("negative scale (flips normals)")
        if any(abs(r) > 1e-4 for r in o.rotation_euler): issues.append("unapplied rotation")
        for m in mats:
            if m.use_nodes:
                for n in m.node_tree.nodes:
                    if n.type == 'TEX_IMAGE' and n.image:
                        w, h = n.image.size
                        if max(w, h) > max_tex: issues.append(f"image {n.image.name} {w}x{h} > {max_tex}")
                        report.append(("IMAGE-TO-REVIEW", n.image.name, f"{w}x{h}"))  # moderation review list
        bm.free(); o.evaluated_get(dg).to_mesh_clear()
        report.append((o.name, tris, issues or "OK"))
        fail |= bool(issues)
    return fail, report
```

Usage: call at the end of the build script; on failure, write the report and exit non-zero. Print the "IMAGE-TO-REVIEW" list for the human moderation check ([Moderation-safe texturing](44%20Moderation-safe%20texturing.md)).

Planned extensions (each is a few lines): texel density per object ([Texel density for Roblox](31%20Texel%20density%20for%20Roblox.md)); face-orientation check by ray casting outward from face centres on closed meshes; dimension check against the manifest; name-prefix check; per-skin total triangles.

Notes:
- n-gons are reported, not failed, because Blender triangulates on export and some flat n-gons are harmless; review them.
- Rotation is reported because the pipeline expects applied transforms; map pieces exported in world position may legitimately keep location, so location isn't checked.
- A minimal self-check: run it on a default cube (expect OK, 12 tris) and on a cube with one face deleted (expect non-manifold edges).

## Failure checklist
- [ ] Ran validation after export instead of before.
- [ ] Warnings printed but the build continued.
- [ ] Image review list ignored.
- [ ] Treated "OK" as visual approval.

## Sources
- [official] Blender Python API: bmesh types (BMEdge.is_manifold, BMFace.calc_area, loop UV layers), Object.evaluated_get, to_mesh (bundled API docs). Consulted for names.
- [official] Roblox specs (one UV set, 0 to 1, one material, watertight, triangle caps) as cited in notes 01 and 18. Read.
- [vault] SmashProductionToolkit README (blender_evidence.py scope). Read.

## Evidence limits
Untested code. `is_manifold` also flags edges on intentionally open meshes; capes and cards should be solidified anyway in SMASH.

## Next exercise
Run the self-check (default cube and holed cube) in headless Blender, fix any API errors, and save the working function into the shared library with that self-check as its test.

Related: [Track O index](INDEX.md) · [Blender Python asset build skeleton](68%20Blender%20Python%20asset%20build%20skeleton.md) · [Export checklist](72%20Export%20checklist.md) · [Watertight meshes and backface culling](18%20Watertight%20meshes%20and%20backface%20culling.md)
