---
title: NetworkSettings.PrintPhysicsErrors — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/NetworkSettings/properties/NetworkSettings.PrintPhysicsErrors
owner: NetworkSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/NetworkSettings.yaml
source_sha256: 41a5b876eb98a89b43d731cc23215440b0a7669bf5a89fcfde008e14e593291f
member_sha256: b48d5cffac9176584cab1ca0d702ec1fe4c90c634f1bd4006ae6e9d753a820f1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NetworkSettings.PrintPhysicsErrors — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NetworkSettings.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#networksettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
NetworkSettings.PrintPhysicsErrors: boolean
```

Whether debug messages will be printed to the output pertaining to physics
replication errors.

When set to `true`, debug messages will be printed to the **Output**
window pertaining to physics replication errors. The following are debug
outputs that are made available:

- `Physics-in old packet` prints for a part that has been updated ahead of
  the packet's submission time. This happens if the packet is received
  late, and a newer packet has already been processed.

- `Physics-in of unidentified {GUID}` prints for an unfound part that is
  trying to be updated because the provided [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) identifier
  was invalid, where `{GUID}` is the unknown [Instance:GetDebugId()](../Instance/GetDebugId%20-%20method.md)
  identifier that is supposed to be targeting the part. This typically
  happens if a part is removed before the physics update packet is
  received.

- `Physics-in of part not in workspace {GUID}` prints for a request to
  update the physics of a part that is not a descendant of the
  [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md), where `{GUID}` is the [Instance:GetDebugId()](../Instance/GetDebugId%20-%20method.md)
  identifier of the target part. This happens if the part was just moved
  out of the [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md), and was previously being simulated.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Diagnostics",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Network"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/NetworkSettings#PrintPhysicsErrors) · [Exact member record](../../../Records/Members/293e2037481ddca54087.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
