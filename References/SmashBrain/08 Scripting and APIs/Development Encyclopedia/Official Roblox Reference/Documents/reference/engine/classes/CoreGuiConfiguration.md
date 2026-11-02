---
title: CoreGuiConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CoreGuiConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CoreGuiConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CoreGuiConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CoreGuiConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service that groups the configuration objects controlling Roblox's built-in
[CoreGui](CoreGui.md) elements.


[CoreGuiConfiguration](CoreGuiConfiguration.md) is a service that groups the per-element
configuration objects controlling Roblox's built-in [CoreGui](CoreGui.md) elements.
When it is added to the data model, it automatically creates one child of each
configuration type — [PlayerListConfiguration](PlayerListConfiguration.md),
[CapturesViewConfiguration](CapturesViewConfiguration.md), and [SelfViewConfiguration](SelfViewConfiguration.md) — and
exposes each of them through a property of the same name.

Each child configuration object inherits
[Enabled](BaseCoreGuiConfiguration.md) to toggle whether its
corresponding core GUI element is displayed.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### CoreGuiConfiguration.CapturesViewConfiguration

References the [CapturesViewConfiguration](CapturesViewConfiguration.md) object that controls the
built-in captures view.


References the [CapturesViewConfiguration](CapturesViewConfiguration.md) object that controls the
built-in captures view — the [CoreGui](CoreGui.md) element that lets players
browse and manage the screenshots and video captures they take within an
experience. The service creates this child automatically, so the property
refers to that instance for the lifetime of the service.


**Type:** CapturesViewConfiguration

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Capture"]

### CoreGuiConfiguration.PlayerListConfiguration

References the [PlayerListConfiguration](PlayerListConfiguration.md) object that controls the
built-in player list.


References the [PlayerListConfiguration](PlayerListConfiguration.md) object that controls the
built-in player list — the [CoreGui](CoreGui.md) element that displays the
players currently in the experience. The service creates this child
automatically, so the property refers to that instance for the lifetime of
the service.


**Type:** PlayerListConfiguration

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### CoreGuiConfiguration.SelfViewConfiguration

References the [SelfViewConfiguration](SelfViewConfiguration.md) object that controls the
built-in self view.


References the [SelfViewConfiguration](SelfViewConfiguration.md) object that controls the
built-in self view — the [CoreGui](CoreGui.md) element that shows players a
preview of their own camera feed. The service creates this child
automatically, so the property refers to that instance for the lifetime of
the service.


**Type:** SelfViewConfiguration

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#coreguiconfiguration) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
