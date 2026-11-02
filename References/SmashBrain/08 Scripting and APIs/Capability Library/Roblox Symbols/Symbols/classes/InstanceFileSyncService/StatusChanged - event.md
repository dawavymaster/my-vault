---
title: InstanceFileSyncService.StatusChanged — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InstanceFileSyncService/events/InstanceFileSyncService.StatusChanged
owner: InstanceFileSyncService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InstanceFileSyncService.yaml
source_sha256: 28aa921bf50f8954da95ce10e1359ef0a1cba14eafd3d026657fafba5b0ed6c0
member_sha256: 021ac7fc82c22721d54f73b5f79c400513f3ef4869dd14d5381f5ccf46a22e2a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InstanceFileSyncService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InstanceFileSyncService.StatusChanged — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InstanceFileSyncService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#instancefilesyncservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InstanceFileSyncService.StatusChanged(instance: Instance, status: InstanceFileSyncStatus)
```

Fires when the synchronization status of an instance changes.

This event fires when the [InstanceFileSyncStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InstanceFileSyncStatus.md) of an
[Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) changes. It passes the affected instance and the new file
sync status enum value.

### Parameters

**instance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The instance whose status changed.

**status** — `InstanceFileSyncStatus` — [InstanceFileSyncStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InstanceFileSyncStatus.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The new synchronization status.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InstanceFileSyncService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InstanceFileSyncService#StatusChanged) · [Exact member record](../../../Records/Members/25d6a3ab41cb12123828.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
