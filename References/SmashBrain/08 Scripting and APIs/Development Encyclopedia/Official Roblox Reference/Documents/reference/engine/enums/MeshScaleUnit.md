---
title: MeshScaleUnit — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MeshScaleUnit.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MeshScaleUnit.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MeshScaleUnit

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MeshScaleUnit.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the real-world unit of length that a source 3D mesh file was
authored in, used by the mesh importer to scale geometry to Roblox studs.


Specifies the unit of length used when the source 3D asset was modeled. The
mesh importer reads this value and applies a conversion factor so that the
imported geometry is proportionally sized in Roblox studs. Choosing the
correct unit ensures that a 1-meter object in the source file arrives at the
correct stud dimensions.


## Items

### Stud

Treats the source mesh as authored in Roblox studs, applying no unit
conversion on import.


**Value:** 0

### Meter

Treats the source mesh as authored in meters and scales it to Roblox studs
on import.


**Value:** 1

### CM

Treats the source mesh as authored in centimeters and scales it to Roblox
studs on import.


**Value:** 2

### MM

Treats the source mesh as authored in millimeters and scales it to Roblox
studs on import.


**Value:** 3

### Foot

Treats the source mesh as authored in feet and scales it to Roblox studs
on import.


**Value:** 4

### Inch

Treats the source mesh as authored in inches and scales it to Roblox studs
on import.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
