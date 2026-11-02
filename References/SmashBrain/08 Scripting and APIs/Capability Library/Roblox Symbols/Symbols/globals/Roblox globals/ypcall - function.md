---
title: Roblox globals.ypcall — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Roblox globals/functions/ypcall
owner: Roblox globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/RobloxGlobals.yaml
source_sha256: 57175b669700cc86192fee6603961bcadd40b6408f06d6db9ed38e6bdde4bb82
member_sha256: 6d35d44fcf89009382c0078b9f2f99c1be9930e055c3955be7a164588efc329b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Roblox globals.ypcall — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/RobloxGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#roblox-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
ypcall(f: function, args: Tuple) -> bool, Variant
```

Legacy function to work around an old task scheduling limitation of
[LuaGlobals.pcall()](../Luau%20globals/pcall%20-%20function.md).

Legacy function to work around an old task scheduling limitation of
[LuaGlobals.pcall()](../Luau%20globals/pcall%20-%20function.md); should not be used for new work (use
[LuaGlobals.pcall()](../Luau%20globals/pcall%20-%20function.md) instead).

### Parameters

**f** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function to be called in protected mode.

**args** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Additional arguments to pass to the function.

### Returns

**Result 1** — `bool`

Whether the function executed successfully without raising an error.

**Result 2** — `Variant`

The return values of the function on success, or the error message on
failure.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/RobloxGlobals#ypcall) · [Exact member record](../../../Records/Members/0207b9113870dcfa2e25.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
