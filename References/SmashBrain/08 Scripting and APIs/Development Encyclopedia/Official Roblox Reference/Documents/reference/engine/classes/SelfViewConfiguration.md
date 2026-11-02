---
title: SelfViewConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SelfViewConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelfViewConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelfViewConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelfViewConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the built-in self view, the [CoreGui](CoreGui.md) element that shows a
player a preview of their own character within an experience.


[SelfViewConfiguration](SelfViewConfiguration.md) is the configuration object for the built-in
self view — the [CoreGui](CoreGui.md) element that shows a player a preview of their
own character within an experience. A single instance is created automatically
as a child of the [CoreGuiConfiguration](CoreGuiConfiguration.md) service and is reached through
[CoreGuiConfiguration.SelfViewConfiguration](CoreGuiConfiguration.md).

It inherits [Enabled](BaseCoreGuiConfiguration.md), which toggles
whether the self view is available, and adds
[Open](SelfViewConfiguration.md), which you can read and write to open
or close the view.


**Inherits:** [BaseCoreGuiConfiguration](BaseCoreGuiConfiguration.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### SelfViewConfiguration.Open

Determines whether the built-in self view is currently open.


When `true`, the self view is open; when `false`, it is closed. Defaults
to `false`. This property does not update when the view is shown or hidden
through [SocialService:ShowSelfView()](SocialService.md) or
[SocialService:HideSelfView()](SocialService.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#selfviewconfiguration) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
