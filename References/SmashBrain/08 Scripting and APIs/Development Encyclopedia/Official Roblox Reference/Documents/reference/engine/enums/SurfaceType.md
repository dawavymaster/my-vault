---
title: SurfaceType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SurfaceType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SurfaceType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SurfaceType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SurfaceType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to determine how a surface should be displayed on a part and how
automatic surface joints should behave.


Used to determine how a surface should be displayed on a part and how
automatic surface joints should behave.


**Deprecation Message:** **SurfaceType** joining is deprecated, leaving only visual changes on the
affected `Class.Part`. It should not be used for future work.


## Items

### Smooth

Adds no details on the surface.


**Value:** 0

### Glue

Adds an "X" pattern across the surface.


**Value:** 1

### Weld

Adds an "X" pattern across the surface.


**Value:** 2

### Studs

Adds square studs across the surface.


**Value:** 3

### Inlet

Adds square holes across the surface where studs would be.


**Value:** 4

### Universal

Adds a checker pattern to the surface using studs and inlets.


**Value:** 5

### Hinge

Adds a yellow hinge to the surface. Parts touching it stick to the
surface, allowing for rotations using physics. This should not be used for
future work and existing instances should be replaced with a
[HingeConstraint](../classes/HingeConstraint.md).


**Value:** 6

### Motor

Functioned identically to a hinge with the addition of a grey ring.


**Value:** 7

### SteppingMotor

Functioned identically to a motor. It may have functioned differently in
the past, but that functionality is non-existent.


**Value:** 8

### SmoothNoOutlines

Previously similar to **Smooth** with outlines but no longer relevant
since outlines have been removed.


**Value:** 10

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
