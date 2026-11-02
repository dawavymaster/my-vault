---
title: PhysicsService:SetPartCollisionGroup — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PhysicsService/methods/PhysicsService:SetPartCollisionGroup
owner: PhysicsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PhysicsService.yaml
source_sha256: b33b07b5136d3a764072c679a39892208ae24de27cbf9d5493aa78cde30c3a8b
member_sha256: bd8868a0c0cd5bcf20456d7aac8e8bfb96769bddd6526edecc50086c2143eaaa
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicsService:SetPartCollisionGroup — method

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
PhysicsService:SetPartCollisionGroup(part: BasePart, name: string) -> ()
```

Sets the collision group of a part.

This method sets the collision group of the specified part to the group
with the specified name. It is equivalent to setting the
[BasePart.CollisionGroupId](../BasePart/CollisionGroupId%20-%20property.md), although calling this method is the
recommended approach.

This method will throw a runtime error in the following circumstances:

- The part parameter is not a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) instance.
- The specified group does not exist.

### Deprecation notice

This method has been deprecated. It's recommended that you set a part's
collision group by **name** through its
[CollisionGroup](../BasePart/CollisionGroup%20-%20property.md) property.

### Parameters

**part** — `BasePart` — [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The part being set.

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of collision group that the part's collision group is being
set to.

### Returns

**Result 1** — `()`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PhysicsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PhysicsService#SetPartCollisionGroup) · [Exact member record](../../../Records/Members/ae0b5ba7b5e63d512383.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
