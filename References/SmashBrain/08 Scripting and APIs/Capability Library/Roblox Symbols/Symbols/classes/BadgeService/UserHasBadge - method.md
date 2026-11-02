---
title: BadgeService:UserHasBadge — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BadgeService/methods/BadgeService:UserHasBadge
owner: BadgeService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BadgeService.yaml
source_sha256: 33591430f4cbf91fd86f66552cf386ea8533f22183502aa4ed26a4cd1bc32f0a
member_sha256: 8a344495ddcf07ab97e0638b4d5f0098867c30304109ab88e16002ad88463cef
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BadgeService:UserHasBadge — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BadgeService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#badgeservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BadgeService:UserHasBadge(userId: User, badgeId: int64) -> boolean
```

Checks whether a user has the badge given the [Player.UserId](../Player/UserId%20-%20property.md) and
the badge ID.

Checks and returns whether a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) owns a badge given their
[UserId](../Player/UserId%20-%20property.md) and the badge ID. You can call the function
from a server script or a [ModuleScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModuleScript.md) eventually required by one.
When calling the method from a client script (a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) or a
[Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with [RunContext](../BaseScript/RunContext%20-%20property.md) of
[RunContext.Client](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md)), it only works for the local user whose client
is running the script.

When called from a server script, any [UserId](../Player/UserId%20-%20property.md) can be
used. If the user with the target user ID has not recently been in the
server, only badge IDs that are associated with the requesting experience
will be checked. If the requested badge ID is not associated with the
requesting experience and the target user has not recently been in the
server, the method behaves as if the badge is not owned.

For users that have recently been in the server, any badge for any
experience can be queried, no matter who created the badge or which
experience it is used for.

### Deprecation notice

This method has been superseded by
[BadgeService:UserHasBadgeAsync()](UserHasBadgeAsync%20-%20method.md) which should be used for new work
instead.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user ID of the user.

**badgeId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The badge ID of the badge.

### Returns

**Result 1** — `boolean`

True if the user has the badge.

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
    "AssetManagement"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BadgeService#UserHasBadge) · [Exact member record](../../../Records/Members/9a0d268937868413f9f6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
