---
title: GroupService:PromptJoinAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GroupService/methods/GroupService:PromptJoinAsync
owner: GroupService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GroupService.yaml
source_sha256: 2f281695005cad04452b33ad28af82aa0453869b6d2d0ec599326bc96b0c80cd
member_sha256: 715770c212aadf91bbddfe561e04791b4b338858811522e2ebd911db09da2b2d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GroupService:PromptJoinAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroupService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#groupservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GroupService:PromptJoinAsync(groupId: int64) -> GroupMembershipStatus
```

Prompts the local [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to join a specified Roblox group via a
native modal.

`PromptJoinAsync()` displays a prompt to the local player through which
they may join the specified Roblox group. The group must exist and the
player must meet the eligibility criteria to join. If the player is
ineligible, this method will return [GroupMembershipStatus.None](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GroupMembershipStatus.md).

Note that you can use [Player:IsInGroupAsync()](../Player/IsInGroupAsync%20-%20method.md) to check the
player's current membership status before calling this method.

If the player successfully joins, any cached results from
[GroupService:GetRolesInGroupAsync()](GetRolesInGroupAsync%20-%20method.md),
[Player:GetRankInGroupAsync()](../Player/GetRankInGroupAsync%20-%20method.md), and
[Player:GetRoleInGroupAsync()](../Player/GetRoleInGroupAsync%20-%20method.md) for that player and group will be
cleared on the client where the prompt was shown.

### Parameters

**groupId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

ID of the group to prompt the player to join. This must be a valid
group ID.

### Returns

**Result 1** — `GroupMembershipStatus` — [GroupMembershipStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GroupMembershipStatus.md)

[GroupMembershipStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GroupMembershipStatus.md) indicating the player's group membership
status after the prompt is closed. If the player closes the prompt
without joining, this will return [GroupMembershipStatus.None](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GroupMembershipStatus.md) or
their previous status if they were already a member.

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
  "GroupService-PromptJoinAsync1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GroupService#PromptJoinAsync) · [Exact member record](../../../Records/Members/bea93d238a08d77add6e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
