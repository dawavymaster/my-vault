---
title: TextChannelWindow — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextChannelWindow.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChannelWindow.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextChannelWindow

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChannelWindow.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

[TextChannelWindow](TextChannelWindow.md) is a [GuiObject](GuiObject.md) that renders in-experience
text chat messages from a linked [TextChannel](TextChannel.md). Place it under a
[ScreenGui](ScreenGui.md) or other [LayerCollector](LayerCollector.md) descendant to display chat
in a custom location and layout.

Set [Target](TextChannelWindow.md) to a [TextChannel](TextChannel.md) to choose
which channel's messages the window shows. The window registers itself with
[TextChatService](TextChatService.md) when added to the data model.

Accepted children: [UICorner](UICorner.md), [UIAspectRatioConstraint](UIAspectRatioConstraint.md),
[UISizeConstraint](UISizeConstraint.md), and scripts ([LocalScript](LocalScript.md), [Script](Script.md),
[ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md%29); other child types are rejected.


**Inherits:** [GuiObject](GuiObject.md)

**Tags:** ["NotBrowsable"]

**Memory Category:** Gui

## Properties

### TextChannelWindow.Target

A reference to the [TextChannel](TextChannel.md) whose messages this window renders.
When set, the window shows messages from the specified channel. Setting
this property to `nil` disconnects the window from any channel so it
displays no messages.

The default value is `nil` (no channel linked).


**Type:** TextChannel

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textchannelwindow) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
