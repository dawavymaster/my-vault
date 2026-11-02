---
title: DeveloperMemoryTag — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DeveloperMemoryTag.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DeveloperMemoryTag.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DeveloperMemoryTag

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DeveloperMemoryTag.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A memory tracking category.


A list of memory categories, and a description of what they are allocated to.


## Items

### Internal

General data that doesn't have any categorization. This could be due to
either internal reasons, or because it simply isn't being tracked
categorically.


**Value:** 0

### HttpCache

A cache of HTTP responses.


**Value:** 1

### Instances

All the Instances present in memory.


**Value:** 2

### Signals

Events, signals, connections, etc.


**Value:** 3

### LuaHeap

All of the data in Luau, including everything happening in core scripts,
built-in data types, etc.


**Value:** 4

### Script

All memory being manipulated and referenced by scripts.


**Value:** 5

### PhysicsCollision

Collision detection in the [Workspace](../classes/Workspace.md).


**Value:** 6

### BaseParts

3D parts used for simulation.


**Value:** 7

### GraphicsSolidModels

Rendering solid models (stuff made with Union, Negate, etc.).


**Value:** 8

### GraphicsMeshParts

Rendering of mesh parts.


**Value:** 10

### GraphicsParticles

Rendering of particles from ParticleEmitters.


**Value:** 11

### GraphicsParts

Rendering of regular parts.


**Value:** 12

### GraphicsSpatialHash

Spatial hash lookup tables of the game world that are used for rendering.


**Value:** 13

### GraphicsTerrain

Rendering of terrain geometry.


**Value:** 14

### GraphicsTexture

Rendering of textures in the game world.


**Value:** 15

### GraphicsTextureCharacter

Rendering of texture composition maps that are generated for Humanoids.


**Value:** 16

### Sounds

Data of sounds in-game.


**Value:** 17

### StreamingSounds

Playback of sounds in-game.


**Value:** 18

### TerrainVoxels

Occupancy/Material data of the Terrain.


**Value:** 19

### Gui

Gui element data and rendering.


**Value:** 21

### Animation

Playback of Animations on Humanoids and AnimationControllers.


**Value:** 22

### Navigation

Pathfinding for Humanoids via the PathfindingService.


**Value:** 23

### GeometryCSG

Geometry mesh data for CSG objects such as [UnionOperation](../classes/UnionOperation.md) and
[PartOperation](../classes/PartOperation.md).


**Value:** 24

### GraphicsSlimModels

Rendering memory for SLIM (streamed level-of-detail instance mesh) model
data.


**Value:** 25

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
