---
title: GroupService:GetGroupInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GroupService/methods/GroupService:GetGroupInfoAsync
owner: GroupService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GroupService.yaml
source_sha256: 2f281695005cad04452b33ad28af82aa0453869b6d2d0ec599326bc96b0c80cd
member_sha256: 53db6f81c359737dfc643f5fdfbeca782888fff31603208f187cdf9ec0609b81
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GroupService:GetGroupInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroupService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#groupservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GroupService:GetGroupInfoAsync(groupId: int64) -> Variant
```

Returns a table containing information about the given group.

Returns a table containing information about the given group.

The table returned is the same format as that returned in
[GroupService:GetAlliesAsync()](GetAlliesAsync%20-%20method.md) and
[GroupService:GetEnemiesAsync()](GetEnemiesAsync%20-%20method.md). This format can be seen below.

```lua
group = {
    Name = "Knights of the Seventh Sanctum",
    Id = 377251,
    Owner = {
        Name = "Vilicus",
        Id = 23415609
    },
    EmblemUrl = "http://www.roblox.com/asset/?id=60428602",
    Description = "We fight alongside the balance to make sure no one becomes too powerful",
    Roles = {
        [1] = {
            Name = "Apprentice",
            Rank = 1
        },
        [2] = {
            Name = "Warrior",
            Rank = 2
        },
        [3] = {
            Name = "Earth Walker",
            Rank = 255
        }
    }
}
```

Note, if a group has no owner the Owner field will be set to `nil`.

This function has a number of useful applications, including loading the
latest description and logo of a group for display in a group base.

### Parameters

**groupId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The group ID of the group.

### Returns

**Result 1** — `Variant`

A dictionary of information about the group.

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
  "GroupService-GetGroupInfoAsync1",
  "Load-Group-Emblem"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GroupService#GetGroupInfoAsync) · [Exact member record](../../../Records/Members/f440a6a8ce89149ba0e5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
