---
title: TextChatMessageProperties — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextChatMessageProperties.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessageProperties.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextChatMessageProperties

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessageProperties.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Overrides [TextChatMessage](TextChatMessage.md) properties when returned by callbacks
defined in [TextChatService.OnIncomingMessage](TextChatService.md) or
[TextChannel.OnIncomingMessage](TextChannel.md).


Overrides [TextChatMessage](TextChatMessage.md) properties like
[ChatWindowMessageProperties](TextChatMessage.md)
and
[BubbleChatMessageProperties](TextChatMessage.md)
when returned by callbacks defined in
[TextChatService.OnIncomingMessage](TextChatService.md) or
[TextChannel.OnIncomingMessage](TextChannel.md). These properties are useful for
customizing the appearance of a message with
[rich text](../../../ui/rich-text.md) tags.

For sample code, see
[Assign chat tags](../../../chat/examples/group-chat-tags.md).

If you return empty strings for any of these properties,
[TextChatService](TextChatService.md) ignores them and **doesn't** override the original
values.


**Inherits:** [Instance](Instance.md)

**Descendants:** [BubbleChatMessageProperties](BubbleChatMessageProperties.md), [ChatWindowMessageProperties](ChatWindowMessageProperties.md)

**Memory Category:** Instances

## Properties

### TextChatMessageProperties.PrefixText

The [TextChatMessage.PrefixText](TextChatMessage.md) to override.


The [TextChatMessage.PrefixText](TextChatMessage.md) to override.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessageProperties.Text

The [TextChatMessage.Text](TextChatMessage.md) to override.


The [TextChatMessage.Text](TextChatMessage.md) to override.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessageProperties.Translation

The [TextChatMessage.Translation](TextChatMessage.md) to override.


The [TextChatMessage.Translation](TextChatMessage.md) to override; represents
[automatically translated](../../../production/localization/automatic-translations.md)
and filtered text messages based on players' localization settings.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textchatmessageproperties) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
