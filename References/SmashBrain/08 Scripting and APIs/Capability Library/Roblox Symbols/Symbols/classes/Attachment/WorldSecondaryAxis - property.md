---
title: Attachment.WorldSecondaryAxis — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Attachment/properties/Attachment.WorldSecondaryAxis
owner: Attachment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Attachment.yaml
source_sha256: 3b9c7bc4a32bf5344663373c75ac2393c0464c86f4e9acae1b1945ab246eb49b
member_sha256: 03d35b1b7c4caee87e2b1a6bc628bf1e35944fa361dbb70554419daf0208b3d6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Attachment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Attachment.WorldSecondaryAxis — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#attachment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Attachment.WorldSecondaryAxis: Vector3
```

Direction of the **Y** axis of the attachment relative to the world,
represented as a unit [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) with a length of 1.

Direction of the **Y** axis of the attachment relative to the world,
represented as a unit [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) with a length of 1. This is the
world-space equivalent of [SecondaryAxis](SecondaryAxis%20-%20property.md),
computed by transforming the local secondary axis through the parent's
[CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md). Setting this property converts the supplied direction
into the parent's local space and updates `SecondaryAxis` accordingly.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Derived World Data",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "Basic"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Attachment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Attachment#WorldSecondaryAxis) · [Exact member record](../../../Records/Members/fe3db0851289380297be.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
