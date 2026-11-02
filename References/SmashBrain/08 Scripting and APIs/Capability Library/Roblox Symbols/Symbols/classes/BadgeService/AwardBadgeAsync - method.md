---
title: BadgeService:AwardBadgeAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BadgeService/methods/BadgeService:AwardBadgeAsync
owner: BadgeService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BadgeService.yaml
source_sha256: 33591430f4cbf91fd86f66552cf386ea8533f22183502aa4ed26a4cd1bc32f0a
member_sha256: a132b56bb289f690e6870ebe3b4dde73aa86ab307e3a1105a3c851d8bb4d44b0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BadgeService:AwardBadgeAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BadgeService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#badgeservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BadgeService:AwardBadgeAsync(userId: User, badgeId: int64) -> boolean
```

Award a badge to a player given the ID of each.

Grants a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) a badge with the [UserId](../Player/UserId%20-%20property.md) and
the badge ID.

In order to successfully award a badge:

- The player must be presently connected to the experience.
- The player must not already have the badge (note that a player may
  delete an awarded badge from their profile and be awarded the badge
  again).
- The badge must be awarded from a server script (a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
  [RunContext](../BaseScript/RunContext%20-%20property.md) of [RunContext.Server](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md) or
  [RunContext.Legacy](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md)) or a [ModuleScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModuleScript.md) eventually required
  by one, not from a client script.
- The badge must be awarded in a place that is part of the experience
  associated with the badge.
- The badge must be enabled; check this using the `IsEnabled` property of
  the badge fetched through [BadgeService:GetBadgeInfoAsync()](GetBadgeInfoAsync%20-%20method.md).

Rate limit is `50 + 35 * [number of users]` per minute.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player.UserId](../Player/UserId%20-%20property.md) of the user the badge is to be awarded to.

**badgeId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the badge to be awarded.

### Returns

**Result 1** — `boolean`

Boolean of `true` if the badge was awarded successfully.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AssetManagement"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "badges---awarding-a-badge"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BadgeService#AwardBadgeAsync) · [Exact member record](../../../Records/Members/383bbc189b76762e0902.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
