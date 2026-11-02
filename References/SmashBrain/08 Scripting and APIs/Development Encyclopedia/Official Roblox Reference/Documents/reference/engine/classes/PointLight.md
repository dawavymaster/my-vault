---
title: PointLight — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PointLight.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointLight.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PointLight

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointLight.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A light source that emits illumination from a single point.


A PointLight is a light source that emits illumination from a single point.
Light is emitted spherically based on the [PointLight.Range](PointLight.md) of the
PointLight.

In order for a PointLight to provide illumination, it must be the direct child
of a [BasePart](BasePart.md) or [Attachment](Attachment.md) (the part or attachment itself
must be a descendant of the [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md%29).

If a PointLight is parented to a part, then the light will emanate from the
part's [BasePart.Position](BasePart.md). If a PointLight is parented to an
attachment, then the light will emanate from the attachment's
[Attachment.WorldPosition](Attachment.md).

For more light types, see the **see also** section.

## See Also

- [SurfaceLight](SurfaceLight.md)
- [SpotLight](SpotLight.md)


**Inherits:** [Light](Light.md)

**Memory Category:** Instances

**Code Samples:** ["pointlight"]

## Properties

### PointLight.Range

The size of the area that the PointLight will illuminate.


The size of the area that the PointLight will illuminate.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
