---
title: TextFilterResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextFilterResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextFilterResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents the result of a call to [TextService:FilterStringAsync()](TextService.md),
used to distribute a filtered string accordingly.


Represents the result of a call to [TextService:FilterStringAsync()](TextService.md).
Used to distribute a filtered string accordingly.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### TextFilterResult:GetChatForUserAsync

Returns the text in a properly filtered manner for the specified
[Player.UserId](Player.md).


This method returns the text in a properly filtered manner for the
specified [Player.UserId](Player.md) using the least restrictive filtering
appropriate for that user, with [Chat](Chat.md) privacy settings of both
users enforced. This should be used in the context of chats between
players, although there are some other cases where text filtering is
required.

The returned string should only be shown to the target user, as it might
not be appropriate for all users.

If this method throws an error, the string should **not** be displayed to
the user. Cases for error include:

- The two users are not allowed to chat, for example if
  [Chat:CanUserChatAsync()](Chat.md) would return `false` for the given
  sender and receiver.
- The user with the ID `toUserId` is not online on the current server.

This function will return immediately in most cases, although it will
yield if the target user has just joined the server and their filtering
info is not yet loaded.


**Parameters**

- toUserId (`int64`): [Player.UserId](Player.md) of the user being chatted.


**Returns**

- result (`string`): Filtered text string.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method is deprecated and returns an empty string. Text filtering
pertaining to chat should be done through `Class.TextChatService`, and
experiences that do not properly filter player-generated chat text may be
subject to moderation.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextFilterResult:GetNonChatStringForBroadcastAsync

Returns the text in a properly filtered manner for all users.


Returns the text in a properly filtered manner for all users. This should
be used in the context of non-chat text that every user can see, such as
for a dialog that lets a user write a message on a sign, visible to all
users on the server even after the author has left.


**Returns**

- result (`string`): Filtered text string.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextFilterResult:GetNonChatStringForUserAsync

Returns the text in a properly filtered manner for the specified
[Player.UserId](Player.md) based on age and other details.


Returns the text in a properly filtered manner for the specified
[Player.UserId](Player.md) based on age and other details. This should be used
in the context of non-chat text that one specific user can see, such as
the name of a pet.


**Parameters**

- toUserId (`int64`): [Player.UserId](Player.md) of the user intended to see/receive the text.


**Returns**

- result (`string`): Filtered text string.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textfilterresult) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
