---
title: ModuleScript.Source — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ModuleScript/properties/ModuleScript.Source
owner: ModuleScript
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ModuleScript.yaml
source_sha256: 825f02f9025ffb852d76046db75bf1f67a7cf5cd7197c4a53a4072b1a596e472
member_sha256: fbd5c5b117fa02fac26a1479637ac6914e276975793649c70bd16110421175fb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModuleScript.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ModuleScript.Source — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModuleScript.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#modulescript) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md).

### Declaration

```text
ModuleScript.Source: ProtectedString
```

The code to be executed.

The code to be executed.

If you want to read or modify a script that the user has open, consider
using the [ScriptEditorService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptEditorService.md) to interact with the Script Editor
instead.

**Type:** `ProtectedString`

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "PluginOrOpenCloud"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModuleScript.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript#Source) · [Exact member record](../../../Records/Members/2aa48656202e0118d51c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
