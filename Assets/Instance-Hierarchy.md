---
title: Instance Hierarchy
created: 2026-11-02
tags:
  - assets
  - roblox
  - rigging
type: system
status: active
---

# Instance Hierarchy

## TL;DR
- Where assets live: `ReplicatedStorage.Assets` (client-visible), `ServerStorage.Assets` (server spawns), `Workspace.Map/<Biome>/<Zone>`, `Workspace.Runtime`.
- Standard model: `MDL_` Model with an invisible, massless `Root` PrimaryPart and `AssetVersion` attribute.
- Covers grouping, pivots and rigging; names follow [[Naming-Conventions]].

Rules for grouping, pivoting and rigging every model. Names follow [[Naming-Conventions]]. Enforced by [[Agent-Core-Directives]].

## 1. Where Assets Live
| Location | Contents |
|---|---|
| `ReplicatedStorage.Assets/<Category>` | Models the client must clone or preview (props, VFX, UI viewport models) |
| `ServerStorage.Assets/<Category>` | Server-only spawns (loot, enemies, Wardens) |
| `Workspace.Map/<Biome>/<Zone>` | Placed level geometry, e.g. `Workspace.Map/Rustreach/Shallows` |
| `Workspace.Runtime` | Everything spawned at runtime; one folder per Service |
| `SoundService/<Group>` | Shared Sounds and SoundGroups |

Categories: `Props`, `Skiffs`, `Tools`, `Characters`, `Enemies`, `Structures`, `VFX`.

## 2. Standard Model Layout
```
Model  MDL_Name_Variant          PrimaryPart = Root, Attributes: AssetVersion, Tier?
├─ Part  Root                    Invisible, CanCollide=false, CanQuery=false, Massless
├─ Folder  Visual                MeshParts: CanCollide=false, CanQuery=false, CanTouch=false
├─ Folder  Collision             Invisible simple Parts/hulls: CanCollide=true
├─ Folder  Attachments           (only if not parented to a specific part)
├─ Folder  FX                    ParticleEmitters, Beams, Lights (disabled by default)
└─ Folder  Sounds                Sound instances, parented to an Attachment when 3D
```
1. **Every model has a `Root`** set as the `PrimaryPart`. The pivot sits at the **base center, touching the ground**, with Y up and −Z forward.
2. **Visual and collision are kept apart.** Visual meshes never collide. Collision uses the fewest simple parts possible, with `CollisionFidelity = Box` or `Hull`, never `PreciseConvexDecomposition` on a moving object.
3. Empty folders are left out.
4. Data goes in **Attributes**, never `StringValue` / `IntValue` objects.
5. No scripts inside models. Behaviour belongs to a Service or Controller ([[Luau-Architecture]]), found by `CollectionService` tag.
6. Models over ~40 parts must be grouped into sub-Models that follow the same layout.

## 3. Static Props & Structures
- `Root` and every part are **Anchored**, with no welds.
- Set `ModelStreamingMode = Atomic` on any prop that must stream in all at once.
- Island structures (Forge, Refinery, Market Stall) carry a `Structure` tag and a `Tier` attribute matching [[Island-Tiers]].

## 4. Physics Assemblies (skiffs, debris, loot)
- Only `Root` decides whether the model is anchored. Every other part is **unanchored** and joined to `Root` with a **WeldConstraint**. Moving parts use a `Motor6D` instead.
- Place `Root` at the center of mass. Visual parts are `Massless = true`, so mass comes from `Root` and the collision parts.
- Set network ownership on the server only.
- Seats: a `Seat` / `VehicleSeat` with an `AttSeat` attachment.

## 5. Rigged Models
| Kind | Controller | Root part | Joints |
|---|---|---|---|
| Player characters | `Humanoid` (R15) | `HumanoidRootPart` | Standard R15 Motor6Ds; do not rename |
| NPCs / enemies / Wardens | `AnimationController` + `Animator` | `HumanoidRootPart` | `Motor6D` named after `Part1` |
| Animated props (doors, cranes) | `AnimationController` + `Animator` | `Root` | `Motor6D` per moving part |
| Tools | `Tool` | `Handle` | `AttGrip` on `Handle`; extra parts welded to `Handle` |

Rigging rules:
1. Every `Motor6D` sits **inside its `Part0`** and is named after its `Part1` (`UpperTorso` → Motor6D `Head`).
2. Bones (skinned meshes) use the same names as the matching joint in the source file. They are never renamed after import.
3. An `Animator` sits inside the `Humanoid` or `AnimationController`, and animations load through it (`ANM_` assets).
4. Enemies use `AnimationController`, not a `Humanoid`, unless they need Humanoid state or physics.
5. Hitboxes go in a `Hitbox` folder of invisible, massless parts with `CanQuery=true` and `CanCollide=false`.

## 6. Import Checklist
- [ ] Root/PrimaryPart set; pivot at base center.
- [ ] Visual parts are non-colliding; collision is simplified.
- [ ] Every name passes [[Naming-Conventions#1. Core Pattern]].
- [ ] No scripts or Value objects inside the model; data is in Attributes.
- [ ] Rig joints follow the rules in [[#5. Rigged Models]].

---

## Related
- [[Naming-Conventions]] · [[Agent-Core-Directives]] · [[Luau-Architecture]] · [[Memory-Management]]

## LihFolk References
- [[Parts Unions and MeshParts]]
- [[Explorer Properties and Selection]]
- [[Character and Creature Pipeline]]
