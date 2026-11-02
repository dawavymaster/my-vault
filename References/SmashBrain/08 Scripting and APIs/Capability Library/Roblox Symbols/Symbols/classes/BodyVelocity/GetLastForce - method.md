---
title: BodyVelocity:GetLastForce — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BodyVelocity/methods/BodyVelocity:GetLastForce
owner: BodyVelocity
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BodyVelocity.yaml
source_sha256: 6e85ae0bff626a8f17fd33bb1339ce301c3f14c50a68cbb6a299e99c38708b42
member_sha256: 174c8e26b011ef5eae0465a2c414fb3c1e2043ab19aa54f9d1ed8ce029296eb0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyVelocity.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BodyVelocity:GetLastForce — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyVelocity.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bodyvelocity) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

This object is deprecated and should not be used for new work. Use
[LinearVelocity](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LinearVelocity.md) instead, and see the
[legacy conversion notes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/physics/mover-constraints.md).

Owner declared inheritance: [BodyMover](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyMover.md).

### Declaration

```text
BodyVelocity:GetLastForce() -> Vector3
```

Not implemented and will always return the `0` vector.

This method is not implemented and it will always return the `0` vector.
You are advised to use [AlignPosition](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignPosition.md) instead.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyVelocity.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BodyVelocity#GetLastForce) · [Exact member record](../../../Records/Members/cf11fbef71c39416012e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
