---
title: ChatCallbackType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ChatCallbackType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ChatCallbackType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ChatCallbackType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ChatCallbackType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies a hook point in the legacy Luau chat pipeline for use with
[Chat:RegisterChatCallback()](../classes/Chat.md) and [Chat:InvokeChatCallback()](../classes/Chat.md).


Enumerates the callback hook points available in the legacy Luau chat system.
Pass a value to [Chat:RegisterChatCallback()](../classes/Chat.md) to bind a function to the
corresponding event, and to [Chat:InvokeChatCallback()](../classes/Chat.md) to invoke the
registered function for that event. Each value targets either the client or
the server; attempting to register a server-only callback on the client (or
vice versa) raises an error.


## Items

### OnCreatingChatWindow

Client-only callback invoked before the chat window is constructed,
allowing custom settings to be supplied.


**Value:** 1

### OnClientSendingMessage

Client-only callback reserved for when the client sends a message; not
currently invoked.


**Value:** 2

### OnClientFormattingMessage

Client-only callback invoked before a message is displayed, allowing its
display data to be modified.


**Value:** 3

### OnServerReceivingMessage

Server-only callback invoked when the server receives a message from a
speaker, allowing the message to be modified or suppressed.


**Value:** 17

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
