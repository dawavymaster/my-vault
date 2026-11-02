---
title: "glTF exporter with a destination contract"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# glTF exporter with a destination contract

Related: [Art animation and media index](INDEX.md) · [Geometry Nodes for controlled physical kit generation](01%20Geometry%20Nodes%20for%20controlled%20physical%20kit%20generation.md) · [fSpy camera matching without unnecessary reinstallation](06%20fSpy%20camera%20matching%20without%20unnecessary%20reinstallation.md) · [Ucupaint for layered materials that can be flattened](12%20Ucupaint%20for%20layered%20materials%20that%20can%20be%20flattened.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender bundled import-export addon |
| Version | Installed io_scene_gltf2 4.4.56; bl_info minimum 4.4.0 |
| Blender 4.4.3 | Installed source metadata directly read; exporter not executed |
| License | Apache-2.0 in installed exporter header |
| Cost | Bundled; no additional purchase |
| Maintenance | Shipped version tied to Blender 4.4 installation |
| Recommendation | Use existing export route |

The installed exporter identifies itself as glTF2.0 support, version 4.4.56, with Blender 4.4.0 as its minimum. This is stronger evidence of the local component than a current online tutorial for a different Blender release. It still does not prove that the destination accepts every exported material or animation feature.

Treat export as a contract between authored intent and supported destination data. For a physical hero prop, list the expected objects, dimensions, pivot, orientation, material slots and texture files before exporting. Separate a rich Blender preview material from the portable surface data required by the game. A procedural material, compositor glow or control rig should never be assumed to survive merely because the file extension is supported.

Adoption plan: keep the bundled exporter and inspect its actual UI or RNA options in the installed version. Export a copy of a small witness collection. Keep a sidecar record containing source revision, selected objects, export options and destination expectations. Do not install another glTF exporter just to make the menu look more capable. Use the established Roblox importer only in a later authorized implementation task.

Acceptance experiment: create or reuse an approved test prop with asymmetry, two materials and a deliberate pivot. Export, reimport into a separate empty Blender scene and compare bounding dimensions, front direction and material assignments. The second stage is a destination import and visual inspection under a known lighting setup; it remains pending here. A Blender round-trip can catch some defects but cannot certify Roblox behavior.

Failure examples include unapplied scale affecting attachment offsets, silently flattened hierarchy, missing packed textures and a normal-map convention mismatch. Report the exact failing stage. Avoid changing the entire model when the problem is one export option. This test should produce a compact reusable export preset only after it succeeds; no preset or project file was changed during research.

## Primary evidence

- [Khronos Blender glTF exporter](https://github.com/KhronosGroup/glTF-Blender-IO)
