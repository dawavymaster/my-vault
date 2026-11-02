---
title: PluginCapabilities.Manifest — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginCapabilities/properties/PluginCapabilities.Manifest
owner: PluginCapabilities
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginCapabilities.yaml
source_sha256: cf8ba964a3cc4b464df498bf369b2bb0a03e0502312224027944ad6b9317177d
member_sha256: 43d5b717cd6132badf7388db35d35cb295bb3dcf62d8b7ef2746ccac1678155d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginCapabilities.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginCapabilities.Manifest — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginCapabilities.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugincapabilities) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginCapabilities.Manifest: string
```

A JSON string declaring the plugin's target data models and requested
permissions.

A JSON-encoded string describing the plugin's declared capabilities. It
contains a `Metadata` object whose `TargetDataModels` array names the data
models the plugin runs against (`Edit`, `Server`, and `Client`), and a
`Permissions` object listing the permissions the plugin requests. Defaults
to
`{"Metadata":{"TargetDataModels": ["Edit", "Server", "Client"]},"Permissions":{}}`,
which targets all three data models and requests no additional
permissions.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginCapabilities.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginCapabilities#Manifest) · [Exact member record](../../../Records/Members/f22d732fe18e606ac653.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
