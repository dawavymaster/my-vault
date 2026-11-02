---
title: TextSource — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextSource.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextSource.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextSource

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextSource.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a speaker in a [TextChannel](TextChannel.md).


Represents a speaker in a [TextChannel](TextChannel.md).

[TextSources](TextSource.md) provide details on permissions users have in
[TextChannels](TextChannel.md). There may be multiple
[TextSources](TextSource.md) for a user if that user belongs in multiple
[TextChannels](TextChannel.md).

Create [TextSources](TextSource.md) with [TextChannel:AddUserAsync()](TextChannel.md),
which adds a [TextSource](TextSource.md) to the [TextChannel](TextChannel.md) as a descendant.

Remove [TextSources](TextSource.md) by calling [TextSource.Destroy](TextSource.md).

Name of a [TextSource](TextSource.md) is the [Player.DisplayName](Player.md) of the user
associated with the [TextSource](TextSource.md) via [TextSource.UserId](TextSource.md).

To learn more about using TextSources, see
[In-Experience Text Chat](../../../chat/in-experience-text-chat.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### TextSource.CanSend

Determines whether the user can send messages to the [TextChannel](TextChannel.md).


Determines whether the user can send messages to the [TextChannel](TextChannel.md).

If `false`, user can only read messages in the [TextChannel](TextChannel.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextSource.UserId

UserId of the user represented by the [TextSource](TextSource.md).


UserId of the user represented by the [TextSource](TextSource.md).

Support for non-user entities may be added in the future via passing in
negative numbers for this property.


**Type:** int64

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textsource) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
