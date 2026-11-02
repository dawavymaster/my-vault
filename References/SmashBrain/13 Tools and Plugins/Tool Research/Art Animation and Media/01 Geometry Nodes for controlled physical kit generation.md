---
title: "Geometry Nodes for controlled physical kit generation"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Geometry Nodes for controlled physical kit generation

Related: [Art animation and media index](INDEX.md) · [Asset Browser as a reviewed internal library](02%20Asset%20Browser%20as%20a%20reviewed%20internal%20library.md) · [glTF exporter with a destination contract](05%20glTF%20exporter%20with%20a%20destination%20contract.md) · [LoopTools for local shape cleanup](07%20LoopTools%20for%20local%20shape%20cleanup.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender builtin |
| Version | Installed Blender 4.4.3; manual is pinned development snapshot |
| Blender 4.4.3 | Builtin present as part of installed Blender; individual new nodes need local verification |
| License | Blender GPL family; no third-party package |
| Cost | No additional software purchase |
| Maintenance | Version tied to Blender; do not auto-upgrade4.4.3 |
| Recommendation | Use existing |

Use this for repeated physical construction: balcony modules, curved conduit, a chain of mechanical plates or a facade whose window spacing must remain editable. The manual describes node groups operating on geometry through the modifier stack. That establishes an authoring mechanism; it does not establish a Roblox runtime procedural generator.

For SMASH, the gain is controlled repetition with a small set of understandable dimensions. Begin with one approved module and expose only meaningful inputs: spacing, count, bend radius and end treatment. Keep a hand-built hero piece beside the generated row. Claude should explain why a repeated form belongs in the design before multiplying it. A hundred identical vents do not repair an inaccurate silhouette.

Adoption plan: use the existing application and a new disposable file. Do not import an arbitrary online node pack. Name the output collection and distinguish editable generator from export copy. Decide which instances must become exportable geometry only at the handoff stage; evaluate the result after modifiers rather than assuming the visible setup exports unchanged. A geometry generator remains unsuitable for replacing the project's non-mesh energy effects.

Acceptance experiment: generate a five-module curved physical railing at two radii. Record its outer dimensions, object count and evaluated triangle count, then export the copy through the existing model pipeline. Check rail ends, repeated UV orientation, surface normals and whether the importer preserves separate objects. Change the module width and repeat. Pass only if the edit propagates predictably and the export remains recognizable from both the reference camera and a side view.

Common failure is a beautiful node graph whose output has coincident faces, unbounded density or invisible dependencies. Another is exposing twenty parameters so revisions become guesswork. Retain the simplest graph that passes the witness and preserve its input values with the export record. No generator was built or tested in this research pass.

## Primary evidence

- [Blender manual Geometry Nodes introduction](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/introduction.rst)
