---
title: "MOC: Blender → Roblox Pipeline"
created: "2026-11-03"
type: reference
status: active
up: "[[Roblox-Dev-Hub]]"
tags:
  - roblox
  - moc
  - 3d
  - blender
---

# MOC: Blender → Roblox Pipeline

## TL;DR
- Path: model → UV → texture → export (FBX/GLB) → import → validate → place. Each stage links its how-to note below.
- Scale: **1 Blender unit = 1 stud** in the startup file (1 stud ≈ 0.28 m real-world). Apply all transforms before export.
- Hard limits: 20k tris per mesh, one material and one UV set per mesh, textures ≤ 1024² on meshes.
- Game budgets (mid-range mobile) live in [[System/Performance-Budgets#4. Content "Bundle" Size]]; the table below is the per-asset breakdown.
- Track each asset with `Templates/Asset-Note-Template.md` (`asset_status`, `tri_count`, `roblox_asset_id`).

## Budgets
| Asset class | Triangles | Texture | Source |
|---|---|---|---|
| Small repeated prop | 100–800 | Shared trim/palette | [[Mesh Optimization for Mobile]] |
| Medium prop | 800–3,000 | Shared atlas | [[Mesh Optimization for Mobile]] |
| Prop (project cap) | ≤ 2,000 | ≤ 1024² | [[System/Performance-Budgets]] |
| Character | ≤ 10,000 | ≤ 1024² | [[System/Performance-Budgets]] |
| Hero landmark | ≤ 20,000 (split meshes) | 2048² max | [[System/Performance-Budgets]] |
| Held weapon | 1,000–5,000 | 256–512 | [[Mesh Optimization for Mobile]] |

Texture rule of thumb: 256² for a 5×5-stud object, 512² for 10×10, 1024² for 20×20.

## 1. Setup & Modeling
- [[Blender Workflow for Roblox Creators]]: startup file, units, modifier stack order.
- [[Modeling Fundamentals for Games]] · [[Low-Poly and Stylized Modeling]] · [[Hard-Surface Modeling]]
- [[Modular Environment Kits]]: snap-grid kits for islands and docks.
- [[Topology and Edge Flow]] · [[Retopology and Decimation]]

## 2. UV & Texturing
- [[UV Unwrapping]] · [[Trim Sheets Atlases and Vertex Colors]]
- [[Hand-Painted and Stylized Texturing]] · [[Texturing and PBR Baking]] · [[Normal Maps and Detail Baking]]

## 3. Rigging & Animation
- [[Modeling Characters for R15 and Custom Rigs]] · [[Blender Armature and Bone Roll Conventions]]
- [[Custom Rigs - Weapons and Props]] · [[Animation Data from Blender to Roblox]]

## 4. Export & Import
- [[Exporting and Validating Models for Roblox]]: hard limits, pivots, collision fidelity, validation script.
- [[Exporting FBX vs GLB]] · [[3D Importer Settings Reference]] · [[Importing Models and Rigs]]
- [[Skill - Roblox Asset Import]]

## 5. Optimize & Place
- [[Mesh Optimization for Mobile]]: per-device cost, instancing and culling traps.
- In-game naming and hierarchy: [[Assets/Naming-Conventions]] · [[Assets/Instance-Hierarchy]]

## AI & Kit Shortcuts
- [[References/Discord/3D-Models/AI-3D-Tools-and-Tips]] · [[References/Discord/3D-Models/One-Stud-Kit]] · [[References/Discord/3D-Models/Free-3D-Asset-Packs]]
- [[References/Discord/Animations/Claude-Animation-Workflow]]

## Related
- Parent: [[Roblox-Dev-Hub]] · Sibling: [[Luau-Architecture-MOC]]
