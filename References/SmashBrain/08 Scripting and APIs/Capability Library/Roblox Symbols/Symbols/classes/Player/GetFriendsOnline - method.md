---
title: Player:GetFriendsOnline — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Player/methods/Player:GetFriendsOnline
owner: Player
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Player.yaml
source_sha256: dae0d1a8e201b3469af11dc317e077b3e08a45245ac7ceb20b777d96c1e7e5f9
member_sha256: 804e0f09286ea6596d008fb8eb6fef06d5034400ba76bb6be6b43d2af6f3b20c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Player:GetFriendsOnline — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#player) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Player:GetFriendsOnline(maxFriends: int = 200) -> Array
```

Returns a dictionary of online friends.

This method returns an array describing the
[LocalPlayer](../Players/LocalPlayer%20-%20property.md)'s currently online friends, up to
a maximum of `maxFriends` entries. It can only be called on the
[Players.LocalPlayer](../Players/LocalPlayer%20-%20property.md); calling it on any other [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) raises
an error. No more than 200 friends are ever returned, and requesting more
logs a warning.

This method has been superseded by
[GetFriendsOnlineAsync()](GetFriendsOnlineAsync%20-%20method.md), which
shares the same behavior and return format. See that method for the full
description of the returned dictionary array.

### Deprecation notice

This method has been superseded by
[GetFriendsOnlineAsync()](GetFriendsOnlineAsync%20-%20method.md).

### Parameters

**maxFriends** — `int`

Default field: `200`.

The maximum number of online friends to return.

### Returns

**Result 1** — `Array`

A dictionary of online friends (see the table above).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Players",
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "how-to-get-a-list-of-online-friends"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Player#GetFriendsOnline) · [Exact member record](../../../Records/Members/dd0365c427863d4e0019.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
