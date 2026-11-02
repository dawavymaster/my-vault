---
title: PluginConnection.Type — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginConnection/properties/PluginConnection.Type
owner: PluginConnection
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginConnection.yaml
source_sha256: ce3295256d6e94dab8f35945ab8b935da7175794eb53db60d5634da3f3fe422b
member_sha256: eb7a21a0599cc041b4d5f5d529f91eb977582216eeeec9ed6b30f2f7546ecec9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnection.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginConnection.Type — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnection.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pluginconnection) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
PluginConnection.Type: PluginConnectionTargetType
```

This [PluginConnectionTargetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PluginConnectionTargetType.md) describes the relationship of the
target data model to the current one.

This [PluginConnectionTargetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PluginConnectionTargetType.md) describes the relationship of the
target data model to the current data model. For example, a value of
[PluginConnectionTargetType.Test](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PluginConnectionTargetType.md) means that the target data model is
a playtest data model spawned from this data model. Alternatively, a value
of [PluginConnectionTargetType.Edit](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PluginConnectionTargetType.md) means the target data model is
the edit session which spawned this test data model. This property is
immutable.

**Type:** `PluginConnectionTargetType` — [PluginConnectionTargetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PluginConnectionTargetType.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnection.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginConnection#Type) · [Exact member record](../../../Records/Members/ff67917e3c40917600a9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
