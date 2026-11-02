---
title: BaseCoreGuiConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BaseCoreGuiConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseCoreGuiConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BaseCoreGuiConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseCoreGuiConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Base class for the configuration objects that control individual built-in
[CoreGui](CoreGui.md) elements.


[BaseCoreGuiConfiguration](BaseCoreGuiConfiguration.md) is the base class inherited by the
per-element configuration objects that control Roblox's built-in
[CoreGui](CoreGui.md) elements: [PlayerListConfiguration](PlayerListConfiguration.md),
[SelfViewConfiguration](SelfViewConfiguration.md), and [CapturesViewConfiguration](CapturesViewConfiguration.md). Each of
these concrete configuration objects is created automatically as a child of
the [CoreGuiConfiguration](CoreGuiConfiguration.md) service.

It defines the shared [Enabled](BaseCoreGuiConfiguration.md)
property that toggles whether the corresponding core GUI element is enabled.


**Inherits:** [Instance](Instance.md)

**Descendants:** [CapturesViewConfiguration](CapturesViewConfiguration.md), [PlayerListConfiguration](PlayerListConfiguration.md), [SelfViewConfiguration](SelfViewConfiguration.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### BaseCoreGuiConfiguration.Enabled

Determines whether the built-in [CoreGui](CoreGui.md) element controlled by this
configuration object is enabled.


When `true`, the built-in [CoreGui](CoreGui.md) element associated with the
inheriting configuration object is enabled; when `false`, that element is
disabled. Enabled is not the same as currently shown. Defaults to `true`.

Each concrete subclass — [PlayerListConfiguration](PlayerListConfiguration.md),
[SelfViewConfiguration](SelfViewConfiguration.md), and [CapturesViewConfiguration](CapturesViewConfiguration.md) —
inherits this property to toggle its respective element.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#basecoreguiconfiguration) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
