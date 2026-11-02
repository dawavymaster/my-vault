---
title: PluginDragEvent — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginDragEvent.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginDragEvent.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginDragEvent

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginDragEvent.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides information about an in-progress drag for the drag events that
plugins can respond to.


[PluginDragEvent](PluginDragEvent.md) provides information about a drag-and-drop operation
that a plugin can respond to. An instance of it is passed as the argument to
the [PluginGui](PluginGui.md) drag events ([PluginGui.PluginDragEntered](PluginGui.md),
[PluginGui.PluginDragMoved](PluginGui.md), [PluginGui.PluginDragLeft](PluginGui.md), and
[PluginGui.PluginDragDropped](https://create.roblox.com/docs/reference/engine/classes/PluginGui.md%29) which fire as a drag started with
[Plugin:StartDrag()](Plugin.md) moves over, into, out of, or is released on a
plugin widget.

It carries the [Sender](PluginDragEvent.md),
[MimeType](PluginDragEvent.md), and
[Data](PluginDragEvent.md) originally supplied to
[Plugin:StartDrag()](Plugin.md), along with the
[Position](PluginDragEvent.md) of the cursor within the widget
receiving the drag.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### PluginDragEvent.Data

The data payload being transferred by the drag.


The data being transferred by the drag, corresponding to the `Data` value
passed to [Plugin:StartDrag()](Plugin.md) when the drag began. This property is
read-only and defaults to an empty string.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginDragEvent.MimeType

The MIME type describing the format of the dragged data, such as
`text/plain`.


Identifies the format of [PluginDragEvent.Data](PluginDragEvent.md), corresponding to
the `MimeType` value passed to [Plugin:StartDrag()](Plugin.md) when the drag
began. This property is read-only and defaults to an empty string.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginDragEvent.Position

The position of the drag relative to the widget receiving it.


The position, in pixels, of the mouse cursor relative to the
[PluginGui](PluginGui.md) widget receiving the drag, updated as the drag moves.
This property is read-only and defaults to `(0, 0)`.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginDragEvent.Sender

A caller-defined string identifying the source of the drag.


A caller-defined string used to identify where the drag originated,
corresponding to the `Sender` value passed to [Plugin:StartDrag()](Plugin.md)
when the drag began. This property is read-only and defaults to an empty
string.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#plugindragevent) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
