---
title: BubbleChatMessageProperties — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BubbleChatMessageProperties.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BubbleChatMessageProperties.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BubbleChatMessageProperties

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BubbleChatMessageProperties.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Overrides [BubbleChatConfiguration](BubbleChatConfiguration.md) properties for an individual bubble
chat message.


Overrides [BubbleChatConfiguration](BubbleChatConfiguration.md) properties for an individual bubble
chat message. Return an instance of this class from the
[TextChatService.OnBubbleAdded](TextChatService.md) callback to customize the appearance of
a single message's bubble; any property set here takes precedence over the
game-wide [BubbleChatConfiguration](BubbleChatConfiguration.md).


**Inherits:** [TextChatMessageProperties](TextChatMessageProperties.md)

**Memory Category:** Instances

## Properties

### BubbleChatMessageProperties.BackgroundColor3

Background color of bubbles.


Background color of bubbles in [Color3](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### BubbleChatMessageProperties.BackgroundTransparency

Background transparency of bubbles.


Background transparency of bubbles.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### BubbleChatMessageProperties.FontFace

Font of the bubble text.


Font of the bubble text in [Font](../datatypes/Font.md).


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### BubbleChatMessageProperties.TailVisible

Determines whether the tail at the bottom of the chat bubble is visible.


Determines whether the tail at the bottom of the chat bubble is visible.
Defaults to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### BubbleChatMessageProperties.TextColor3

Color of bubble text.


Color of bubble text in [Color3](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### BubbleChatMessageProperties.TextSize

Size of bubble text.


Size of bubble text.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
