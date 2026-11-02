---
title: SurfaceGuiBase — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SurfaceGuiBase.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceGuiBase.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SurfaceGuiBase

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceGuiBase.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Base class for containers that render [GuiObjects](GuiObject.md) onto a face
of a [BasePart](BasePart.md) in the 3D world.


[SurfaceGuiBase](SurfaceGuiBase.md) is the [LayerCollector](LayerCollector.md) base class for containers
that render their [GuiObject](GuiObject.md) descendants onto a face of a
[BasePart](BasePart.md) in the 3D world. [SurfaceGui](SurfaceGui.md) and [AdGui](AdGui.md) inherit
from it.

The target part is set through the [Adornee](SurfaceGuiBase.md)
property; if no adornee is specified, the container renders on its parent when
that parent is a [BasePart](BasePart.md). The [Face](SurfaceGuiBase.md)
property selects which surface of the part the UI is projected onto.


**Inherits:** [LayerCollector](LayerCollector.md)

**Descendants:** [AdGui](AdGui.md), [SurfaceGui](SurfaceGui.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### SurfaceGuiBase.Active

Determines whether the [SurfaceGui](SurfaceGui.md) sinks user input; `true` by
default.


This property determines whether the [SurfaceGui](SurfaceGui.md) will sink input,
for example if the parent or [Adornee](SurfaceGuiBase.md) part
contains a [ClickDetector](ClickDetector.md) class like [DragDetector](DragDetector.md).

Note that interactive UI elements like [ImageButtons](ImageButton.md)
and [TextButtons](TextButton.md) inside a [SurfaceGui](SurfaceGui.md) will only
receive user input if they are parented to the [PlayerGui](PlayerGui.md) (the
[SurfaceGui.Adorneee](SurfaceGui.md) property can be used to target a part in the
3D world while the [SurfaceGui](SurfaceGui.md) itself remains in the
[PlayerGui](https://create.roblox.com/docs/reference/engine/classes/PlayerGui.md%29). Additionally, the part's
[CanQuery](BasePart.md) property must be `true` for the
interactive UI element to receive input.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGuiBase.Adornee

[BasePart](BasePart.md) on which to apply the [SurfaceGui](SurfaceGui.md), overriding the
default parent association.


[BasePart](BasePart.md) on which to apply the [SurfaceGui](SurfaceGui.md), overriding the
default parent association.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### SurfaceGuiBase.Face

[NormalId](../enums/NormalId.md) face upon which to apply the [SurfaceGui](SurfaceGui.md).


[NormalId](../enums/NormalId.md) face of the [SurfaceGui](SurfaceGui.md) parent (or its
[Adornee](https://create.roblox.com/docs/reference/engine/classes/SurfaceGuiBase.md%29) upon which to apply the
[SurfaceGui](SurfaceGui.md).


**Type:** NormalId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#surfaceguibase) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
