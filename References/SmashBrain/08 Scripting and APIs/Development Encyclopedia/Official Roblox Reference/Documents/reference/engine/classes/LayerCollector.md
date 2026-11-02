---
title: LayerCollector — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/LayerCollector.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LayerCollector.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LayerCollector

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LayerCollector.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class of 2D UI containers which render [GuiObjects](GuiObject.md)
in layers.


**LayerCollector** is the base class of 2D UI containers which render
[GuiObject](GuiObject.md) descendants, such as [ScreenGui](ScreenGui.md).

For performance improvements, the appearance of a [LayerCollector](LayerCollector.md) is
cached until one of the following events occurs:

- A descendant is added to or removed from it.
- A property of a descendant changes.
- A property of the [LayerCollector](LayerCollector.md) itself changes.


**Inherits:** [GuiBase2d](GuiBase2d.md)

**Descendants:** [BillboardGui](BillboardGui.md), [PluginGui](PluginGui.md), [ScreenGui](ScreenGui.md), [SurfaceGuiBase](SurfaceGuiBase.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### LayerCollector.Enabled

Toggles the visibility of this [LayerCollector](LayerCollector.md).


Toggles the visibility of this [LayerCollector](LayerCollector.md). When `false`, the
UI contents will not render, process user input, or update in response to
changes.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### LayerCollector.ResetOnSpawn

Determines if the [LayerCollector](LayerCollector.md) resets (deletes itself and
re-clones into the player's [PlayerGui](https://create.roblox.com/docs/reference/engine/classes/PlayerGui.md%29) every time the player's
character respawns.


When set to `false` and this [LayerCollector](LayerCollector.md) is a direct child of
[StarterGui](StarterGui.md), it will only be cloned into each player's
[PlayerGui](PlayerGui.md) once and it will not be deleted when the player's
character respawns.

When set to `true` (default), or if this [LayerCollector](LayerCollector.md) is an
**indirect** descendant of [StarterGui](StarterGui.md), it will be cloned into each
player's [PlayerGui](PlayerGui.md) when their character respawns, and it will
delete itself when the player's character respawns again.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### LayerCollector.ZIndexBehavior

Controls how [GuiObject.ZIndex](GuiObject.md) behaves on all descendants of this
[LayerCollector](LayerCollector.md).


Controls how [GuiObject.ZIndex](GuiObject.md) behaves on all descendants of this
[LayerCollector](LayerCollector.md).

With [ZIndexBehavior.Sibling](../enums/ZIndexBehavior.md) (default), children always render above
their parents, and the [ZIndex](GuiObject.md) is used to decide
the order in which children of a single UI object will render over each
other.

[ZIndexBehavior.Global](../enums/ZIndexBehavior.md) sorts all descendants according to the
[ZIndex](GuiObject.md), then breaks ties using the hierarchy
order. As a result, descendants of a [GuiObject](GuiObject.md) need to have a
[ZIndex](GuiObject.md) value that's at least as high as the
parent, or they will render underneath their parent.


**Type:** ZIndexBehavior

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### LayerCollector:GetLayoutNodeTree

**Returns**

- result (`Dictionary`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method should not be used for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#layercollector) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
