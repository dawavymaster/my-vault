---
title: ChatWindowConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ChatWindowConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChatWindowConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Configures properties of the default chat window.


Configures properties of the default text chat window. It is parented to
[TextChatService](TextChatService.md).

#### Chat UI composition

The default chat UI is composed of two separate elements: the **chat window**
(message list) configured by this object, and the **chat input bar**
configured by [ChatInputBarConfiguration](ChatInputBarConfiguration.md). Each element reports its own
`AbsoluteSize` and `AbsolutePosition` independently. To determine the total
screen bounds of the entire chat UI, combine values from both configurations
by computing the union of the two rectangles.


**Inherits:** [TextChatConfigurations](TextChatConfigurations.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

**Code Samples:** ["ChatWindowConfiguration-Get-Total-Chat-Bounds"]

## Properties

### ChatWindowConfiguration.AbsolutePosition

Actual screen position of the default chat window, in pixels.


Read-only property that provides the screen position of the default chat
window (message list) in pixels. Behaves similarly to
[GuiBase2d.AbsolutePosition](GuiBase2d.md).

This value represents only the message list portion of the chat UI, not
the entire chat interface. To get the total bounds including the input
bar, see [ChatInputBarConfiguration.AbsolutePosition](ChatInputBarConfiguration.md) and combine
both regions. See the code example in the class description above.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.AbsoluteSize

Actual screen size of the default chat window, in pixels.


Read-only property that provides the screen size of the default chat
window (message list) in pixels. Behaves similarly to
[GuiBase2d.AbsoluteSize](GuiBase2d.md).

This value represents only the message list portion of the chat UI, not
the entire chat interface. To get the total bounds including the input
bar, see [ChatInputBarConfiguration.AbsoluteSize](ChatInputBarConfiguration.md) and combine both
regions. See the code example in the class description above.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.BackgroundColor3

Background color of the default chat window.


Background color of the default chat window. If the background color is
not overridden, this value will respect the user's
[GuiService.PreferredTransparency](GuiService.md) by making the menu more gray as
the transparency of the menu decreases. Default value is
[Color3.new(25, 27, 29)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.BackgroundTransparency

Background transparency of the default chat window.


Background transparency of the default chat window as a number between `0`
and `1`. This value is multiplied with the user's
[GuiService.PreferredTransparency](GuiService.md) to create the effective
background transparency used by the chat window, which may be more opaque
than this value set here. Default value is `0.3`.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.Enabled

Whether to show the default chat window.


Whether to show the default chat window. Set to `false` to hide.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.FontFace

Font used to render text in the default chat window.


Font used to render text in the default chat window. Default is
[Font.BuilderSansMedium](../enums/Font.md).


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.HeightScale

Factor by which the height of the default chat window should be scaled.


Factor by which the height of the default chat window should be scaled.
Must be a value between `0.5` and `2`. Defining a value outside of range
clamps the actual value to the closest bound.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.HorizontalAlignment

Horizontal alignment of the chat window.


Horizontal alignment of the chat window. Behaves similarly to
[UIGridStyleLayout.HorizontalAlignment](UIGridStyleLayout.md). Setting to
[Left](../enums/HorizontalAlignment.md) or [Right](../enums/HorizontalAlignment.md) adding
a small padding away from touching the corresponding horizontal edge of
the screen. Setting to [Center](../enums/HorizontalAlignment.md) aligns the window
in the horizontal middle of the screen. Default value is
[Left](../enums/HorizontalAlignment.md).


**Type:** HorizontalAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.TextColor3

Color of the text in default chat window.


Color of the text in default chat window. Default value is
[Color3.new(255, 255, 255)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.TextSize

Size of the text in default chat window.


Size of the text in default chat window. Default value is `14`.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.TextStrokeColor3

Color of the text stroke for text in default chat window.


Color of the text stroke for text in default chat window. Default value is
[Color3.new(0, 0, 0)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.TextStrokeTransparency

Transparency of the text stroke for text in default chat window.


Transparency of the text stroke for text in default chat window. Default
value is `0.5`.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.VerticalAlignment

Vertical alignment of the chat window.


Vertical alignment of the chat window. Behaves similarly to
[UIGridStyleLayout.VerticalAlignment](UIGridStyleLayout.md). Setting to
[Top](../enums/VerticalAlignment.md) or [Bottom](../enums/VerticalAlignment.md) adds a
small padding away from touching the corresponding edge of the screen.
Setting to [Center](../enums/VerticalAlignment.md) aligns the window in the
vertical middle of the screen. Default value is
[Top](../enums/VerticalAlignment.md).


**Type:** VerticalAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatWindowConfiguration.WidthScale

Factor by which the width of the default chat window should be scaled.


Factor by which the width of the default chat window should be scaled.
Must be a value between `0.5` and `2`. Defining a value outside of range
clamps the actual value to the closest bound.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

## Methods

### ChatWindowConfiguration:DeriveNewMessageProperties

Creates a new [ChatWindowMessageProperties](ChatWindowMessageProperties.md) instance that can be
used to customize the appearance of messages in the chat window.


Creates a new [ChatWindowMessageProperties](ChatWindowMessageProperties.md) instance that can be
used to customize the appearance of messages in the chat window.
[ChatWindowMessageProperties](ChatWindowMessageProperties.md) inherits from
[TextChatMessageProperties](TextChatMessageProperties.md).

This is intended to be used during custom
[TextChatService.OnChatWindowAdded](TextChatService.md) callbacks.


**Code Samples:** ["TextChatService-User-Chat", "ChatWindowConfiguration-DeriveNewMessageProperties"]

**Returns**

- result (`ChatWindowMessageProperties`): A new [ChatWindowMessageProperties](ChatWindowMessageProperties.md) instance whose values you
can modify and return from a [TextChatService.OnChatWindowAdded](TextChatService.md)
callback to customize how individual messages appear in the chat
window.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#chatwindowconfiguration) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
