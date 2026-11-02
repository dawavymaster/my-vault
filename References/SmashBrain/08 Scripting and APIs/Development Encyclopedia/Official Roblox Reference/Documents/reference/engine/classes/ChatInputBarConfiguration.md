---
title: ChatInputBarConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ChatInputBarConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChatInputBarConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Configures properties of the default chat input bar.


Configures properties of the default text chat input bar. It is parented to
[TextChatService](TextChatService.md).

#### Chat UI composition

The default chat UI is composed of two separate elements: the **chat window**
(message list) configured by [ChatWindowConfiguration](ChatWindowConfiguration.md), and the **chat
input bar** configured by this object. Each element reports its own
`AbsoluteSize` and `AbsolutePosition` independently. To determine the total
screen bounds of the entire chat UI, combine values from both configurations
by computing the union of the two rectangles.


**Inherits:** [TextChatConfigurations](TextChatConfigurations.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

**Code Samples:** ["ChatWindowConfiguration-Get-Total-Chat-Bounds"]

## Properties

### ChatInputBarConfiguration.AbsolutePosition

Actual screen position of the default chat input bar in pixels.


Read-only property that provides the screen position of the default chat
input bar in pixels. Behaves similarly to
[GuiBase2d.AbsolutePosition](GuiBase2d.md).

This value represents only the input bar portion of the chat UI, not the
entire chat interface. To get the total bounds including the message list,
see [ChatWindowConfiguration.AbsolutePosition](ChatWindowConfiguration.md) and combine both
regions.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.AbsoluteSize

Actual screen size of the default chat input bar in pixels.


Read-only property that provides the screen size of the default chat input
bar in pixels. Behaves similarly to [GuiBase2d.AbsoluteSize](GuiBase2d.md).

This value represents only the input bar portion of the chat UI, not the
entire chat interface. To get the total bounds including the message list,
see [ChatWindowConfiguration.AbsoluteSize](ChatWindowConfiguration.md) and combine both regions.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.AutocompleteEnabled

Whether to enable autocomplete for the chat input bar.


Whether to enable autocomplete for the chat input bar. Set to `false` to
disable autocomplete.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.BackgroundColor3

Background color of the default chat input bar.


Background color of the default chat input bar. Default value is
[Color3.new(25, 27, 29)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.BackgroundTransparency

Background transparency of the default chat input bar.


Background transparency of the default chat input bar as a number between
`0` and `1`. This value is multiplied with the user's
[GuiService.PreferredTransparency](GuiService.md) to create the effective
background transparency used by the chat input bar, which may be more
opaque than this value set here. Default value is `0.2`.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.Enabled

Whether to show the default chat input bar.


Whether to show the default chat input bar. Set to `false` to hide.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.FontFace

Font used to render text in the default chat input bar.


Font used to render text in the default chat input bar. Default is
[Font.BuilderSansMedium](../enums/Font.md).


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.IsFocused

Whether the default chat input bar is focused or not.


Indicates whether the default chat input bar is focused or not. Useful for
firing property changed events so you can implement callback functions
that respond to changes in the input bar's focus state.


**Code Samples:** ["ChatInputBarConfiguration-Typing-Indicator"]

**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.KeyboardKeyCode

Additional key users can press to trigger focusing on the default chat
input bar.


Additional key users can press to trigger focusing on the default chat
input bar. Useful when you want to have an extra hotkey for focusing in
addition to the <kbd>/</kbd> key.


**Type:** KeyCode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.PlaceholderColor3

Color of the text of the placeholder text in the default chat input bar.


Color of the text of the placeholder text in the default chat input bar.
Default value is [Color3.new(178, 178, 178)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.TargetTextChannel

A reference to the target [TextChannel](TextChannel.md).


Determines which [TextChannel](TextChannel.md) to use when the user sends a message
with the default chat input bar.


**Type:** TextChannel

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.TextBox

Reference to a designated [TextBox](TextBox.md) instance that sends messages on
behalf of the user.


Reference to a designated [TextBox](TextBox.md) instance that sends messages on
behalf of the user. You can use it to further integrate your custom chat
input bar UI into your experience by freely manipulating appearance,
location, and layout. When opting to set this property to a custom
[TextBox](TextBox.md), you don't need to write any code for the following
behavior:

- When a user types a message and presses [KeyCode.Return](../enums/KeyCode.md), the
  message will be sent to
  [ChatInputBarConfiguration.TargetTextChannel](ChatInputBarConfiguration.md).
- When a message is sent, [TextBox.Text](TextBox.md) will automatically clear.

For security, some limitations are imposed on the [TextBox](TextBox.md) when it
is promoted to [ChatInputBarConfiguration.TextBox](ChatInputBarConfiguration.md). Luau code will
not be able to:

- Change the [TextBox.Text](TextBox.md) property.
- Use the [TextBox:CaptureFocus()](TextBox.md) or [TextBox:ReleaseFocus()](TextBox.md)
  methods.


**Type:** TextBox

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.TextColor3

Color of the text in default chat input bar.


Color of the text in default chat input bar. Default value is
[Color3.new(255, 255, 255)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.TextSize

Size of the text in default chat input bar.


Size of the text in default chat input bar. Default value is `14`.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.TextStrokeColor3

Color of the text stroke for text in default chat input bar.


Color of the text stroke for text in default chat input bar. Default value
is [Color3.new(0, 0, 0)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### ChatInputBarConfiguration.TextStrokeTransparency

Transparency of the text stroke for text in default chat input bar.


Transparency of the text stroke for text in default chat input bar.
Default value is `0.5`.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#chatinputbarconfiguration) — 15 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
