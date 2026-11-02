---
title: Material — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/Material.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Material.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Material

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Material.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Materials used for parts and/or terrain.


The following base materials are used for [parts](../../../parts/index.md)
and/or [terrain](../../../parts/terrain.md). See the
[Materials](../../../parts/materials.md) guide for more details on using and
modifying materials.


## Items

### Plastic

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 256

### SmoothPlastic

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 272

### Neon

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 288

### Wood

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 512

### WoodPlanks

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 528

### Marble

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 784

### Basalt

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 788

### Slate

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 800

### CrackedLava

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 804

### Concrete

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 816

### Limestone

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 820

### Granite

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 832

### Pavement

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 836

### Brick

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 848

### Pebble

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 864

### Cobblestone

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 880

### Rock

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 896

### Sandstone

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 912

### CorrodedMetal

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 1040

### DiamondPlate

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 1056

### Foil

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 1072

### Metal

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 1088

### Grass

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1280

### LeafyGrass

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1284

### Sand

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1296

### Fabric

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 1312

### Snow

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1328

### Mud

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1344

### Ground

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1360

### Asphalt

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1376

### Salt

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1392

### Ice

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1536

### Glacier

Applies to [BasePart](../classes/BasePart.md) and [Terrain](../classes/Terrain.md).


**Value:** 1552

### Glass

Applies to [BasePart](../classes/BasePart.md) only. Note that refraction of light through
this material is not supported on mobile devices due to computational
limitations.


**Value:** 1568

### ForceField

Must be used on a [MeshPart](../classes/MeshPart.md) with UVs laid out to cover much of the
0:1 UV space or more (larger is better). The [MeshPart](../classes/MeshPart.md) must also
have a texture applied to its [TextureID](../classes/MeshPart.md), and
that texture image must have a wide value range since the material
displays the range from dark/black to light/white values. Obtain
[this model](https://create.roblox.com/store/asset/15507769146/ForceFieldMesh)
for a functional example.


**Value:** 1584

### Air

Applies to [Terrain](../classes/Terrain.md) only.


**Value:** 1792

**Tags:** ["NotBrowsable"]

### Water

Applies to [Terrain](../classes/Terrain.md) only.


**Value:** 2048

**Tags:** ["NotBrowsable"]

### Cardboard

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2304

### Carpet

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2305

### CeramicTiles

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2306

### ClayRoofTiles

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2307

### RoofShingles

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2308

### Leather

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2309

### Plaster

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2310

### Rubber

Applies to [BasePart](../classes/BasePart.md) only.


**Value:** 2311

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
