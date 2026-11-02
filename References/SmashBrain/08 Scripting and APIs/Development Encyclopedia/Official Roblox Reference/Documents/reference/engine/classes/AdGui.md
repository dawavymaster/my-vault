---
title: AdGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AdGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A surface-based GUI that displays immersive ads on a face of a [Part](Part.md) in
the 3D world.


[AdGui](AdGui.md) is a [SurfaceGuiBase](SurfaceGuiBase.md) that renders immersive display ads
onto a face of the [Part](Part.md) it's adorned to. When no ad is available, it
shows the creator-supplied [AdGui.FallbackImage](AdGui.md), or a default Roblox
fallback image when that property is empty.

To render ads, the [AdGui](AdGui.md) must be adorned to a block [Part](Part.md)
that's a descendant of [Workspace](Workspace.md), must be the only surface GUI on that
face, and must be at least the minimum eligible size. When these conditions
aren't met, the object displays a placeholder image in Studio's edit view and
renders nothing in a running experience.


**Inherits:** [SurfaceGuiBase](SurfaceGuiBase.md)

**Memory Category:** Internal

## Properties

### AdGui.AdShape

Determines the shape of the ad displayed by the [AdGui](AdGui.md).


Determines the shape of the ad rendered by the [AdGui](AdGui.md), including
the creative's aspect ratio on the part surface. Defaults to
[HorizontalRectangle](../enums/AdShape.md), which is the only served shape aside
from the sentinel [Undefined](../enums/AdShape.md).


**Type:** AdShape

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### AdGui.EnableVideoAds

Enables the AdGui to serve video ads.


The property enables the AdGui to serve video ads.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Monetization"]

### AdGui.FallbackImage

The image the [AdGui](AdGui.md) displays when no ad is available to serve.


A creator-supplied image that the [AdGui](AdGui.md) displays when it has no
served ad to render. Defaults to an empty content string; while empty, the
[AdGui](AdGui.md) renders a default Roblox fallback image instead.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### AdGui.FallbackImageContent

The [Content](../datatypes/Content.md) equivalent of [AdGui.FallbackImage](AdGui.md) that
supports asset URIs and [EditableImage](EditableImage.md) objects.


A [Content](../datatypes/Content.md)-typed property that holds the fallback image the
[AdGui](AdGui.md) displays when no served ad is available. It is the
content-typed backing for [AdGui.FallbackImage](AdGui.md) (a legacy
`TextureId` string); writing to either property updates the same
underlying storage. Unlike `FallbackImage`, this property accepts
[asset URIs](../../../projects/assets/index.md#asset-uris) and references
to [EditableImage](EditableImage.md) objects. When empty, the [AdGui](AdGui.md) renders a
default Roblox fallback image instead.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### AdGui.Status

Indicates whether the [AdGui](AdGui.md) is currently displaying a served ad.


A read-only property that reports whether the [AdGui](AdGui.md) is actively
displaying a served ad. It's [Active](../enums/AdUnitStatus.md) when the
[AdGui](AdGui.md) is rendering ad content, and [Inactive](../enums/AdUnitStatus.md)
otherwise.


**Type:** AdUnitStatus

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI", "Monetization"]

## Callbacks

### AdGui.OnAdEvent

Used to react to the AdGui events.


**Parameters**

- eventInfo (`Dictionary`): Options table for the method:

- `PlayerId` – The user ID of the player related to the ad event.
- `AdEventType` – A `AdEventType` enum value describing the AdGui
  events.


**Returns**

- result (`boolean`): Whether the callback has successfully reacted to the event.


**Tags:** ["Deprecated"]

**Deprecation Message:** This callback has been deprecated and will never be called.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI", "Monetization"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#adgui) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
