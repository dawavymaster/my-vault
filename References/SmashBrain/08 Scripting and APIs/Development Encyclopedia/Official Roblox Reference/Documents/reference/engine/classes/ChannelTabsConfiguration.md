---
title: ChannelTabsConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ChannelTabsConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChannelTabsConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChannelTabsConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChannelTabsConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Configures properties of the optional channel tabs in the default chat window.


Configures properties of the optional channel tabs in the default chat window.
It is parented to [TextChatService](TextChatService.md).

To learn more, see
[Customizing the Chat Window](../../../chat/chat-window.md).


**Inherits:** [TextChatConfigurations](TextChatConfigurations.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### ChannelTabsConfiguration.AbsolutePosition

Actual screen position of the channel tab bar, in pixels.


Read-only property that provides the screen position of the channel tab
bar in pixels. Behaves similarly to [GuiBase2d.AbsolutePosition](GuiBase2d.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.AbsoluteSize

Actual screen size of the channel tab bar, in pixels.


Read-only property that provides the screen size of the channel tab bar in
pixels. Behaves similarly to [GuiBase2d.AbsoluteSize](GuiBase2d.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.BackgroundColor3

Background color of the channel tabs.


Background color of the channel tabs. If the background color is not
overridden, this value will respect the user's
[GuiService.PreferredTransparency](GuiService.md) by making the menu more gray as
the transparency of the menu decreases. Default value is
[Color3.new(25, 27, 29)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.BackgroundTransparency

Background transparency of the channel tabs.


Background transparency of the channel tabs as a number between `0` and
`1`. This value is multiplied with the user's
[GuiService.PreferredTransparency](GuiService.md) to create the effective
background transparency used by the channel tabs, which may be more opaque
than this value set here. Default value is `0`.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.Enabled

Whether to show the channel tabs.


Whether to show the channel tabs. Set to `false` to hide.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.FontFace

Font used to render text in the channel tabs.


Font used to render text in the channel tabs. Default is
[Font.BuilderSansBold](../enums/Font.md).


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.HoverBackgroundColor3

Background color of a channel tab when hovering over it.


Background color of a channel tab when hovering over it. Default value is
[Color3.new(125, 125, 125)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.SelectedTabTextColor3

Color of text in a selected tab.


Color of text in a selected tab. Default value is
[Color3.new(255, 255, 255)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.TextColor3

Color of text in an unselected tab.


Color of text in an unselected tab. Default value is
[Color3.new(175, 175, 175)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.TextSize

Size of the text in channel tabs.


Size of the text in channel tabs. Default value is `14`.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.TextStrokeColor3

Color of the text stroke for text in channel tabs.


Color of the text stroke for text in channel tabs. Default value is
[Color3.new(0, 0, 0)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChannelTabsConfiguration.TextStrokeTransparency

Transparency of the text stroke for text in channel tabs.


Transparency of the text stroke for text in channel tabs. Default value is
`1`.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#channeltabsconfiguration) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
