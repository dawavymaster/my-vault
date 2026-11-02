---
title: JointsService:ShowPermissibleJoints — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/JointsService/methods/JointsService:ShowPermissibleJoints
owner: JointsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/JointsService.yaml
source_sha256: cecdb6a718bf074737bdc13d8a62a9828aca9f19f5fc5e08528a8f912e23ddd1
member_sha256: d798a91522671c36e1bec2671f3d7a2cd2578949496e17294a15cdd7f0b4b23f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/JointsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# JointsService:ShowPermissibleJoints — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/JointsService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#jointsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "Deprecated"]`.

**Owner deprecation notice:**

This service has been deprecated in favor of
[constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/physics/mechanical-constraints.md) which should be used
for surface connections instead

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
JointsService:ShowPermissibleJoints() -> ()
```

When used it will visibly display a potential surface connection between
the two [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md), which were set with
[JointsService:SetJoinAfterMoveTarget()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/JointsService.md) and
[JointsService:SetJoinAfterMoveInstance()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/JointsService.md).

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/JointsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/JointsService#ShowPermissibleJoints) · [Exact member record](../../../Records/Members/1c592ea923294a8437f5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
