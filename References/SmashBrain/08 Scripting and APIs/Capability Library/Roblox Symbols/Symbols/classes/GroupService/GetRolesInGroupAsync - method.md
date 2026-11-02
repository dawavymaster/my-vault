---
title: GroupService:GetRolesInGroupAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GroupService/methods/GroupService:GetRolesInGroupAsync
owner: GroupService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GroupService.yaml
source_sha256: 2f281695005cad04452b33ad28af82aa0453869b6d2d0ec599326bc96b0c80cd
member_sha256: 99b3d71d0adf1bf5851640a02c456c3dbfe33331bbe223a318496281e6106316
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GroupService:GetRolesInGroupAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroupService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#groupservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GroupService:GetRolesInGroupAsync(userId: User, groupId: int64) -> Variant
```

Returns all roles held by the specified user in the specified group,
supporting multi-role group membership.

Returns a table describing all roles the specified user holds in the
specified group. In a multi-role world, a user may belong to more than one
role simultaneously.

The returned table has the following structure:

| Key      | Type    | Description                                                       |
| -------- | ------- | ----------------------------------------------------------------- |
| IsMember | boolean | `true` if the user is a member of the group                       |
| Roles    | array   | Array of role tables (empty if not a member or no non-base roles) |

Each entry in the `Roles` array has the following structure:

| Key  | Type    | Description              |
| ---- | ------- | ------------------------ |
| Id   | integer | Unique role ID           |
| Name | string  | Display name of the role |
| Rank | integer | Rank value (0–255)       |

The `Roles` array is ordered from the highest role to the lowest role.
Only public roles are included. A role's `Rank` value is retained for
backwards compatibility, but does not determine its position in the role
hierarchy. Use the stable `Id` to identify a role.

This method supersedes [Player:GetRankInGroupAsync()](../Player/GetRankInGroupAsync%20-%20method.md) and
[Player:GetRoleInGroupAsync()](../Player/GetRoleInGroupAsync%20-%20method.md), which return only the member's
highest public role.

This call may not yield the most up-to-date information. Results are
cached per user and group, so multiple calls with the same `userId` and
`groupId` may yield the same result until the cache expires. The caching
behavior is on a per-peer basis: a server does not share the same cache as
a client.

When a player joins a group in-experience due to a call to
[GroupService:PromptJoinAsync()](PromptJoinAsync%20-%20method.md), any cached result for that player
and group will be cleared on the client where the prompt was shown.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user's ID.

**groupId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The group's ID.

### Returns

**Result 1** — `Variant`

A table with two fields: `IsMember` (boolean) and `Roles` (array of
public role tables). Each role table contains `Id` (integer), `Name`
(string), and `Rank` (integer). The array is ordered from highest to
lowest role.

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
    "Groups"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GroupService-GetRolesInGroupAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GroupService#GetRolesInGroupAsync) · [Exact member record](../../../Records/Members/f7452cccec83befa77ea.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
