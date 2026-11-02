---
title: PointsService:AwardPoints — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PointsService/methods/PointsService:AwardPoints
owner: PointsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PointsService.yaml
source_sha256: 02913d67c1d8f9a38e6c3967920ced63f1058a603369ec06343ff02951094642
member_sha256: 4ea44c4d7dd782a5c07c8eb679df90f6f822ab7c582688594880dfa24fcd5222
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PointsService:AwardPoints — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PointsService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pointsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "Deprecated"]`.

**Owner deprecation notice:**

This class was once used to control an ancient achievement system since
removed and deprecated. It and its members should not be used in new work.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PointsService:AwardPoints(userId: int64, amount: int) -> Tuple
```

Attempts to award the user with the specified [Player.UserId](../Player/UserId%20-%20property.md) the
specified number of points.

This function attempts to award the user with the specified
[Player.UserId](../Player/UserId%20-%20property.md) the specified number of points.

If successful, this function will return the UserId of the user the points
were awarded to, the number of points awarded, the new total number of
points the user has in the game and another value which appears to always
be 0.

This function will cause an error if the specified UserId is not positive
or if the number of points specified is 0.

The function can be used to award a negative number of points to a user
however.

### Deprecation notice

This function was once part of the `PointService` class used to control an
ancient achievement system since removed and deprecated. It should not be
used in new work.

### Parameters

**userId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**amount** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

### Returns

**Result 1** — `Tuple`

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
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "PointsService-AwardPoints1",
  "PointsService-AwardPoints"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PointsService#AwardPoints) · [Exact member record](../../../Records/Members/4d08a7f750202d34f924.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
