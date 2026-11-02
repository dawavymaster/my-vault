---
title: Asset Naming Conventions
created: 2026-11-02
tags:
  - assets
  - naming
  - roblox
type: system
status: active
---

# Asset Naming Conventions

## TL;DR
- Pattern `Prefix_Name_Variant[_Suffix]`: uppercase type prefix, PascalCase name, variant always present (`01` if single).
- No spaces, dashes or dots; use world terms, never `New`/`Final`.
- Validation regex included in §1.

Strict naming rules for every asset and Instance in the project. They are enforced by [[Agent-Core-Directives]], and model structure follows [[Instance-Hierarchy]].

## 1. Core Pattern
```
Prefix_Name_Variant[_Suffix]
```
| Segment | Rule | Example |
|---|---|---|
| `Prefix` | Fixed uppercase type code from [[#2. Prefixes]] | `MDL` |
| `Name` | PascalCase, singular, ASCII only, no spaces | `SkiffHull` |
| `Variant` | PascalCase descriptor **or** two-digit index | `Rusted`, `01` |
| `Suffix` | Only where a table below defines one (map type, LOD) | `Normal`, `LOD1` |

- Segments are separated by a single `_`. No `-`, spaces, dots or trailing underscores.
- Every asset has a `Variant`. Use `01` when there is only one, so `_02` can be added later without renaming.
- Use names from the game's world (`Rustplate`, `Stormglass`, `Warden`), never vague words like `Thing`, `New` or `Final`.
- **Validation regex:** `^[A-Z]{2,4}_[A-Z][A-Za-z0-9]*_([A-Z][A-Za-z0-9]*|\d{2})(_[A-Z0-9][A-Za-z0-9]*)?$`

## 2. Prefixes
| Prefix | Asset type | Example |
|---|---|---|
| `MDL` | Model (grouped object) | `MDL_Skiff_Starter` |
| `MSH` | MeshPart / uploaded mesh | `MSH_RustplateCrate_01` |
| `TEX` | Texture / image used in 3D (Decal, SurfaceAppearance map) | `TEX_RustplateCrate_01_Color` |
| `MAT` | MaterialVariant | `MAT_Stormglass_Cracked` |
| `UI` | 2D image for GUIs (icons, 9-slice) | `UI_IconScrap_01` |
| `SFX` | Sound effect | `SFX_CutterHeavy_Swing_01` |
| `MUS` | Music track | `MUS_Hub_Calm_01` |
| `AMB` | Ambient loop | `AMB_EyeWall_Storm_01` |
| `ANM` | Animation | `ANM_Cutter_Swing_01` |
| `VFX` | ParticleEmitter / Beam / Trail | `VFX_StormSpark_01` |

## 3. Meshes & Textures
| Rule | Detail |
|---|---|
| Mesh ↔ texture match | A texture uses its mesh's `Name_Variant` exactly: `MSH_SkiffHull_01` → `TEX_SkiffHull_01_Color` |
| Map suffixes | `_Color`, `_Normal`, `_Roughness`, `_Metalness` (SurfaceAppearance). No other suffixes |
| LODs | `_LOD0` (full) … `_LOD2`; `LOD0` may be left out on the base mesh |
| Tiling materials | `MAT_` + material + condition: `MAT_Rustplate_Worn`; its maps are `TEX_Rustplate_Worn_Color`, … |
| Source files | Same name as the uploaded asset (`MSH_SkiffHull_01.fbx`) so assets can be traced back |

## 4. Audio
- Pattern: `SFX_<Source>_<Action>_<NN>`. Random variations are numbered `_01`, `_02`, … and picked at runtime.
- Loops end in `Loop` within the Action: `AMB_Refinery_HumLoop_01`.
- Sound groups (SoundService) are PascalCase plurals: `Effects`, `Music`, `Ambience`, `UI`.

## 5. Instances & Code
These have no prefix. PascalCase names describe what the Instance is.

| Instance | Rule | Example |
|---|---|---|
| Parts inside a model | Role name | `Root`, `Hull`, `Mast` |
| Attachments | `Att` + purpose | `AttGrip`, `AttMuzzle`, `AttSeat` |
| Motor6D / welds | Named after the Part they move (`Part1`) | `Mast` |
| Folders | PascalCase plural | `Visual`, `Collision`, `Sounds` |
| Services / Controllers | `<Name>Service` / `<Name>Controller` ([[Luau-Architecture]]) | `ProgressionService` |
| Remotes | `<Domain><Action>`, verb in the present tense | `CrewSendInvite`, `RequestIslandTierUnlock` |
| Attributes | PascalCase | `Tier`, `AssetVersion` |
| Collision groups | PascalCase | `Players`, `Debris` |

## 6. Checklist (before an asset is imported or published)
- [ ] The name matches the regex in [[#1. Core Pattern]].
- [ ] The prefix matches the asset type in [[#2. Prefixes]].
- [ ] Texture and mesh names pair up in [[#3. Meshes & Textures]].
- [ ] No duplicate name inside the same parent.

---

## Related
- [[Instance-Hierarchy]] · [[Agent-Core-Directives]] · [[Luau-Architecture]]

## LihFolk References
- [[Naming Items Zones and Abilities]]
- [[Asset Pipelines]]
