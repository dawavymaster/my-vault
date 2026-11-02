---
title: CapturesViewConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CapturesViewConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CapturesViewConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CapturesViewConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CapturesViewConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the built-in captures view, the [CoreGui](CoreGui.md) element that lets
players browse and manage screenshots and video captures they take within an
experience.


[CapturesViewConfiguration](CapturesViewConfiguration.md) is the per-element configuration object that
controls the built-in captures view — the [CoreGui](CoreGui.md) element that lets
players browse and manage the screenshots and video captures they take within
an experience. It's created automatically as a child of the
[CoreGuiConfiguration](CoreGuiConfiguration.md) service.

It inherits [Enabled](BaseCoreGuiConfiguration.md) to toggle whether
the captures view is displayed, and adds
[Open](CapturesViewConfiguration.md) to control whether the view is
currently open.


**Inherits:** [BaseCoreGuiConfiguration](BaseCoreGuiConfiguration.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### CapturesViewConfiguration.Open

Determines whether the built-in captures view is currently open.


When `true`, the built-in captures view is open and shown to the player;
when `false`, the view is closed. Defaults to `false`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Capture"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#capturesviewconfiguration) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
