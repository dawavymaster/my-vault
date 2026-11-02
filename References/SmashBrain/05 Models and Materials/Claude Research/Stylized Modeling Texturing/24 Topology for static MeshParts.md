---
title: Topology for static MeshParts
tags: [research, claude-campaign, track-o, modeling, topology, triangles]
date: 2026-10-25
---
# Topology for static MeshParts

## Purpose
Most SMASH meshes are static: props, weapons welded to R6 bones, skin pieces, arena pieces. None deform. This note sets topology rules for that case, which differ from character-modelling rules.

## Mechanism
Polycount's topology principles for in-game models: optimise for a good silhouette, define edge loops where deformation happens, minimise extreme changes between vertex normals for good shading, and allow sensible UV seams. For a low-poly game mesh, triangles are fine as long as every edge is there for a reason. Add polygons where there is curvature, fewer where it is flat, and don't spend polygons that don't change the silhouette. Avoid T-vertices, doubled faces, gaps, flipped and internal faces.

Two engine facts matter:
- **Triangles are what count.** Every quad becomes two triangles; the importer chooses the split direction, which can turn a quad into a "ridge" or a "valley". If that matters (a bent quad), triangulate yourself before export.
- **Vertex count is the real cost.** UV seams, hard edges and material boundaries duplicate vertices in the GPU. Over-splitting UVs or smoothing creates more vertices than the modelling app shows. Align UV seams with hard edges so the splits coincide.

Roblox's specs ask for quads where possible and no n-gons, but those refer to the modelling stage; Roblox's own tutorial says the same. Paauwe (80.lv) adds a practical point: each UV seam adds vertices, so cut only where needed.

## Application to Smash Universe
Rules for static SMASH meshes:
1. Model in quads for editing comfort; export as is or triangulated. Use a Triangulate modifier (Beauty, keep custom normals) as the last modifier when a face is non-planar.
2. Collapse support loops that only existed for subdivision. A static low-poly prop doesn't need subdivision-ready topology.
3. No long thin triangles across big faces (they shade badly and rasterise inefficiently). Break big n-gons with a few clean cuts.
4. Remove faces buried inside other meshes and the underside of floor-bound props, unless a cutscene shows them.
5. Make curved parts read round with segments, not with dense flat areas ([Segment counts and curvature budget](25%20Segment%20counts%20and%20curvature%20budget.md)).
6. Separate disconnected pieces into separate objects only when they need a different material or must move independently; otherwise keep them in one mesh to save draw calls.
7. Owner rule: organic and curved surfaces must look sculpted and smooth. Low triangle count is never an excuse for visible facets.

Shedu's (80.lv) pre-export checklist is a good model: normals, applied scale, origin placement, non-manifold geometry, triangulated for engine, no n-gons or long thin triangles.

## Failure checklist
- [ ] Subdivision support loops left on a static prop.
- [ ] A non-planar quad that flips its fold on import.
- [ ] More UV islands than hard edges require.
- [ ] Faceting on a curved surface because segments were cut to save tris.
- [ ] Hidden faces kept (or visible ones deleted).

## Sources
- [community wiki] Polycount, Topology, http://wiki.polycount.com/wiki/Topology. Read the principles section in full.
- [community wiki] Polycount, Polygon Count, http://wiki.polycount.com/wiki/Polygon_Count. Read in full: triangles versus polygons, vertex splits.
- [official] Roblox, General mesh specifications, https://create.roblox.com/docs/art/modeling/specifications. Read.
- [lead] 80.lv, Shedu (Toro & Spirits) and Paauwe (Warhammer sword) interviews. URLs in note 67. Read via fetch.
- [vault] Owner preferences 2026-10-11 (smooth, never faceted). Read.

## Evidence limits
Rules are standard practice. Studio's triangulation direction for quads was not observed.

## Next exercise
Run the validation script (note 69) on three existing SMASH props and count non-planar quads, n-gons and thin triangles.

Related: [Track O index](INDEX.md) · [Watertight meshes and backface culling](18%20Watertight%20meshes%20and%20backface%20culling.md) · [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md) · [UV unwrapping for stylised props](30%20UV%20unwrapping%20for%20stylised%20props.md)
