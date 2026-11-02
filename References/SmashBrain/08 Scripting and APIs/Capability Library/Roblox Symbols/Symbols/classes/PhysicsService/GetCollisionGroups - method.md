---
title: PhysicsService:GetCollisionGroups — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PhysicsService/methods/PhysicsService:GetCollisionGroups
owner: PhysicsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PhysicsService.yaml
source_sha256: b33b07b5136d3a764072c679a39892208ae24de27cbf9d5493aa78cde30c3a8b
member_sha256: ab1a7235b1c141bb20fffda4f4d3a7ec9446861368755c262dd22bb7072aa3ca
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicsService:GetCollisionGroups — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PhysicsService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#physicsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

**Owner deprecation notice:**

This service has been deprecated in favor of per-world collision group
configuration through [WorldRoot](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WorldRoot.md) which should be used for collision
group management. Existing [PhysicsService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PhysicsService.md) calls will forward to
[Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md).

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PhysicsService:GetCollisionGroups() -> Array
```

Returns a table with info on all of the place's collision groups.

Returns a table with info on all of the place's collision groups. Each
value in the returned table is itself a table containing three members:

<table>
  <thead>
    <tr>
      <th>Member</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>id</td>
      <td>integer</td>
      <td>The ID of the group.</td>
    </tr>
    <tr>
      <td>mask</td>
      <td>integer</td>
      <td>The collision group's mask; only for internal use.</td>
    </tr>
    <tr>
      <td>name</td>
      <td>string</td>
      <td>The name of the collision group.</td>
    </tr>
  </tbody>
</table>

### Deprecation notice

This method has been superseded by
[GetRegisteredCollisionGroups()](../WorldRoot/GetRegisteredCollisionGroups%20-%20method.md)
which should be used for all new work.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of tables, each containing `name` (string), `id` (integer),
and `mask` (integer) fields for a registered collision group.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PhysicsService#GetCollisionGroups) · [Exact member record](../../../Records/Members/b999a6eb905611639bba.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
