---
title: Studio.DefaultScriptSyncFileType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Studio/properties/Studio.DefaultScriptSyncFileType
owner: Studio
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Studio.yaml
source_sha256: f46214517c57f4bf1ea4b7f9b0ad7f235c935eb5f352fa25168911fb6071b676
member_sha256: b08d082cc851c45f2828d638c1bd04a5f670452d794d857beaa7ef711ad798b8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Studio.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Studio.DefaultScriptSyncFileType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Studio.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studio) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Studio.DefaultScriptSyncFileType: DefaultScriptSyncFileType
```

Sets the default file type used when syncing scripts to the file system.

Sets the default file type used when syncing scripts to the file system.
This must be set in Studio Settings > Studio tab.

**Type:** `DefaultScriptSyncFileType` — [DefaultScriptSyncFileType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DefaultScriptSyncFileType.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxScriptSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Directories",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Studio.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Studio#DefaultScriptSyncFileType) · [Exact member record](../../../Records/Members/c859f7da3f6bf350680e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
