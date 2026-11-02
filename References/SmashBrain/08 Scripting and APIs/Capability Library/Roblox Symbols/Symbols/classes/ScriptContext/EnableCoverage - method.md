---
title: ScriptContext:EnableCoverage — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptContext/methods/ScriptContext:EnableCoverage
owner: ScriptContext
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptContext.yaml
source_sha256: 782d4dfaaf89b7ae2eba67e4d020456fe0f26a96701ae6edb8c8614ad6ecb9a9
member_sha256: 81817e0e71726c5e3982a3a729813a15fa3c13dbc402b229b2097918e016eeff
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptContext:EnableCoverage — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptContext.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptcontext) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptContext:EnableCoverage(instance: Instance) -> ()
```

Marks an instance and its descendant scripts for code-coverage tracking.
Requires `PluginOrOpenCloud` security.

Requires `PluginOrOpenCloud` security; not callable from game scripts.
Registers `instance` as a coverage root so the engine records per-line and
per-function execution coverage for `instance` and every script descended
from it. Retrieve the recorded data with
[ScriptContext:GetCoverageStats()](GetCoverageStats%20-%20method.md).

### Parameters

**instance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The instance to track; coverage is recorded for this instance and
every script descended from it.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "PluginOrOpenCloud"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptContext#EnableCoverage) · [Exact member record](../../../Records/Members/c83f6db19ea9a6323c8d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
