---
title: ControllerBase.Active — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ControllerBase/properties/ControllerBase.Active
owner: ControllerBase
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ControllerBase.yaml
source_sha256: 4f4375099624b9bb552249b8d81c981b1249b9c284763b7a73638f6802dc4efa
member_sha256: 98a196c4bc6cf0a9f8c7a1fbd6d500e2bb61bc20257b27f2124d07cd25514b19
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerBase.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ControllerBase.Active — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerBase.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#controllerbase) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ControllerBase.Active: boolean
```

Whether this controller is currently the active controller of its
[ControllerManager](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerManager.md).

Indicates whether this controller is the one currently driving its parent
[ControllerManager](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ControllerManager.md). The manager activates the controller referenced
by its [ControllerManager.ActiveController](../ControllerManager/ActiveController%20-%20property.md) property and sets that
controller's `Active` to `true`; when the controller is no longer the
active one, it is deactivated and `Active` returns to `false`. This
property is read-only and defaults to `false`.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerBase.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ControllerBase#Active) · [Exact member record](../../../Records/Members/28a8200c0b55cf07e6ce.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
