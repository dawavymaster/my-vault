---
title: SpotLight — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SpotLight.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpotLight.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SpotLight

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpotLight.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A light source that emits light directionally in the shape of a cone with a
spherical base.


A **Spotlight** emits light of a specified [Color](Light.md) and
[Brightness](Light.md) in the shape of a cone with a spherical
base. This object is ideal for **directional** light sources like flashlights
and headlights.

[Range](SpotLight.md) controls the distance of illumination and
[Angle](SpotLight.md) defines the angle of light emission from the
cone's apex as illustrated below.

A spotlight must be a direct child of a [BasePart](BasePart.md) or [Attachment](Attachment.md)
and will exhibit the following behavior:

- When the spotlight is parented to a [BasePart](BasePart.md), the
  [Face](SpotLight.md) property determines the face of the part from
  which light emanates.

- Although [Attachments](Attachment.md) don't have faces, the
  [Face](SpotLight.md) property determines the axis of the attachment
  from which light emanates; **-Z** is front, **+X** is right, **+Y** is top,
  etc.

See also [SurfaceLight](SurfaceLight.md) and [PointLight](PointLight.md).


**Inherits:** [Light](Light.md)

**Memory Category:** Instances

## Properties

### SpotLight.Angle

The angle of which the light is shone from the SpotLight.


The angle of which the light is shone from the SpotLight.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SpotLight.Face

Sets the side of the parent that the SpotLight comes from.


Sets the side of the parent that the SpotLight comes from.


**Type:** NormalId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SpotLight.Range

The size of the area that the SpotLight will illuminate.


The size of the area that the SpotLight will illuminate.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
