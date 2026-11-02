---
title: TextChatMessageStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TextChatMessageStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextChatMessageStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextChatMessageStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextChatMessageStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the status of a [TextChatMessage](../classes/TextChatMessage.md).


Indicates the status of a [TextChatMessage](../classes/TextChatMessage.md). The
[TextChatMessage.Status](../classes/TextChatMessage.md) property is set by
[TextChannel:SendAsync()](../classes/TextChannel.md) to report the outcome of an attempted send. A
status of [TextChatMessageStatus.Success](TextChatMessageStatus.md) means the message passed all
server-side checks; any other value identifies the reason the message was
blocked or has not yet completed delivery.


## Items

### Unknown

Generic failed status for any other [TextChannel:SendAsync()](../classes/TextChannel.md)
failures.


**Value:** 1

### Success

Message has no issues.


**Value:** 2

### Sending

Message is sending.


**Value:** 3

### TextFilterFailed

Text filter failed to process the message.


**Value:** 4

### Floodchecked

Message is from a user sending messages too frequently.


**Value:** 5

### InvalidPrivacySettings

Message can't be sent because of the user's chat privacy settings.


**Value:** 6

### InvalidTextChannelPermissions

Message's [TextSource](../classes/TextSource.md) is either not in the intended
[TextChannel](../classes/TextChannel.md) or [TextSource.CanSend](../classes/TextSource.md) is `false`.


**Value:** 7

### MessageTooLong

Message is too long.


**Value:** 8

### ModerationTimeout

Message can't be sent because the user has an active moderation timeout on
chat.


**Value:** 9

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
