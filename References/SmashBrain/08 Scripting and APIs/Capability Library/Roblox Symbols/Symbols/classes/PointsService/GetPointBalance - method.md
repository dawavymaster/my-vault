---
title: PointsService:GetPointBalance — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PointsService/methods/PointsService:GetPointBalance
owner: PointsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PointsService.yaml
source_sha256: 02913d67c1d8f9a38e6c3967920ced63f1058a603369ec06343ff02951094642
member_sha256: d2cda29f05c233ad4a5dfee2f95594c217cd2fd7c5cacefe46e8133651e7ad5f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PointsService:GetPointBalance — method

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
PointsService:GetPointBalance(userId: int64) -> int
```

Returns the total number of points the given player has across all games.

This function returns the total number of points the given player has
across **_all_** games.

### Deprecation notice

This function was once part of the `PointService` class used to control an
ancient achievement system since removed and deprecated. It should not be
used in new work.

### Parameters

**userId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

### Returns

**Result 1** — `int`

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PointsService#GetPointBalance) · [Exact member record](../../../Records/Members/7ce3a3b80eb430e48934.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
