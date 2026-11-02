---
title: SurfaceLight — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SurfaceLight.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceLight.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SurfaceLight

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceLight.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A light source that emits illumination of a specified color and brightness
from a face for a specified range.


A SurfaceLight is a light source that emits illumination of a specified
[Light.Color](Light.md) and [Light.Brightness](Light.md) from a
[SurfaceLight.Face](SurfaceLight.md) for a specified [SurfaceLight.Range](SurfaceLight.md).

In order for a SurfaceLight to provide illumination, it must be the direct
child of a [BasePart](BasePart.md) or [Attachment](Attachment.md) (the part or attachment
itself must be a descendant of the Workspace). If a SurfaceLight is parented
to a part, then the light will emanate from the part's selected face(s). If
parented to an attachment SurfaceLight is equivalent to a [SpotLight](SpotLight.md).

For more light types, please see the **see also** section.

## See Also

- [PointLight](PointLight.md)
- [SpotLight](SpotLight.md)


**Inherits:** [Light](Light.md)

**Memory Category:** Instances

**Code Samples:** ["surfacelight"]

## Properties

### SurfaceLight.Angle

The angle of which the light is shone from the SurfaceLight.


The angle of which the light is shone from the SurfaceLight.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceLight.Face

Sets the side of the parent that the SurfaceLight comes from.


Sets the side of the parent that the SurfaceLight comes from.


**Type:** NormalId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceLight.Range

The distance from the SurfaceLight's face that will illuminate.


The distance from the SurfaceLight's face that will illuminate.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
