---
title: Feature — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Feature.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Feature.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Feature

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Feature.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for the legacy motor system.


The base class for the legacy motor system.


**Inherits:** [Instance](Instance.md)

**Descendants:** [Hole](Hole.md), [MotorFeature](MotorFeature.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### Feature.FaceId

Sets what side of the Parent the object is on.


Sets what side of the Parent the object is on.


**Type:** NormalId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### Feature.InOut

Controls how the Feature is positioned on it's parent's surface, in
correspondence to the Feature's [Feature.LeftRight](Feature.md) and
[Feature.TopBottom](Feature.md) properties.


Controls how the Feature is positioned on it's parent's surface, in
correspondence to the Feature's [Feature.LeftRight](Feature.md) and
[Feature.TopBottom](Feature.md) properties.


**Type:** InOut

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### Feature.LeftRight

Controls whether the feature is shifted to the left, center, or right on
the surface.


Controls whether the feature is shifted to the left, center, or right on
the surface.


**Type:** LeftRight

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### Feature.TopBottom

Controls whether the feature is shifted to the top, center, or bottom on
the surface.


Controls whether the feature is shifted to the top, center, or bottom on
the surface.


**Type:** TopBottom

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#feature) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
