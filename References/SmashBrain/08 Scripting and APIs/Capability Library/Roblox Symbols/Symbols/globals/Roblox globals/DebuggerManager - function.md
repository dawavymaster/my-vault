---
title: Roblox globals.DebuggerManager — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Roblox globals/functions/DebuggerManager
owner: Roblox globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/RobloxGlobals.yaml
source_sha256: 57175b669700cc86192fee6603961bcadd40b6408f06d6db9ed38e6bdde4bb82
member_sha256: e15ac27a5b8728ea14218b943b2bcd3c03338a5f0ce00364249b2f85687cb90b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Roblox globals.DebuggerManager — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/RobloxGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#roblox-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
DebuggerManager() -> DebuggerManager
```

Refers to the legacy `DebuggerManager` class which acts as an interface
for the Luau debugger feature.

Returns the legacy `DebuggerManager` class which acts as an interface for
Roblox's Luau debugger feature.

This function is not recognized by Luau's analysis tool and will raise an
undefined global warning.

### Deprecation notice

The `DebuggerManager` is obsolete and serves little to no use case for
developers.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `DebuggerManager`

The DebuggerManager singleton instance.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/RobloxGlobals#DebuggerManager) · [Exact member record](../../../Records/Members/fcd2e3ae072eed7ef801.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
