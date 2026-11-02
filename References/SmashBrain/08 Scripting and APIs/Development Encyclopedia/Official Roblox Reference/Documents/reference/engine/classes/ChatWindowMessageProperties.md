---
title: ChatWindowMessageProperties — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ChatWindowMessageProperties.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowMessageProperties.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChatWindowMessageProperties

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowMessageProperties.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Customizes the appearance of an individual text chat message displayed in the
chat window.


Can be used to customize the appearance of text chat messages sent to the
ChatWindow. Inherits from `TextChatMessageProperies`. To create a new
`ChatWindowMessageProperties` instance, use
[ChatWindowConfiguration:DeriveNewMessageProperties()](ChatWindowConfiguration.md) which will have
the current properties from [ChatWindowConfiguration](ChatWindowConfiguration.md).

```lua
local TextChatService = game:GetService("TextChatService")

local ChatWindowConfiguration = TextChatService:FindFirstChildOfClass("ChatWindowConfiguration")

TextChatService.OnChatWindowAdded = function(message: TextChatMessage)
  -- Derive chat message properties
  local properties = ChatWindowConfiguration:DeriveNewMessageProperties()

  -- Change color of message within the chat window
  properties.TextColor3 = Color3.fromRGB(255, 121, 121)

  return properties
end
```


**Inherits:** [TextChatMessageProperties](TextChatMessageProperties.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### ChatWindowMessageProperties.FontFace

Font used to render text in the chat window.


Determines the font used to render text in the chat window. Default is
[Font.BuilderSansMedium](../enums/Font.md).


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatWindowMessageProperties.PrefixTextProperties

Determines the properties of the
[PrefixText](TextChatMessage.md) preceding the chat message.


Determines the properties of the [TextChatMessage.PrefixText](TextChatMessage.md)
preceding the chat message.


**Type:** ChatWindowMessageProperties

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatWindowMessageProperties.TextColor3

Color of the text in the chat window.


Determines the color of the text in the chat window. Default value is
[Color3.fromRGB(255, 255, 255)](../datatypes/Color3.md) (white).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatWindowMessageProperties.TextSize

Size of the text in the chat window.


Determines the size of the text in the chat window.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatWindowMessageProperties.TextStrokeColor3

Stroke color applied to text in the chat window.


Determines the stroke color applied to text in the chat window. Default
value is [Color3.fromRGB(0, 0, 0)](../datatypes/Color3.md) (black).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### ChatWindowMessageProperties.TextStrokeTransparency

Transparency of the stroke applied to text in the chat window.


Determines the transparency of the stroke applied to text in the chat
window. Default value is `0.5`.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#chatwindowmessageproperties) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
