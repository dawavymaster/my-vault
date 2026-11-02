---
title: ScriptProfilerService:ServerStart — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptProfilerService/methods/ScriptProfilerService:ServerStart
owner: ScriptProfilerService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptProfilerService.yaml
source_sha256: e1d3cff7c506c391969d8f38c1a38a53409c057b552acc1ab22bc6d3b19d3873
member_sha256: b3ce7da610fc39d498c52197a6fcf022296cf851002fa9763c1a2678d82b837d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptProfilerService:ServerStart — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptProfilerService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptprofilerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptProfilerService:ServerStart(frequency: int?) -> ()
```

Begins Luau script profiling on the server.

Begins profiling the Luau scripts running on the server. The profiler
periodically samples running Luau threads at `frequency` samples per
second; if `frequency` is omitted it defaults to `1000`, and a value
outside the range `[1, 10000]` raises an error.

### Parameters

**frequency** — `int?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional sampling frequency in samples per second. Defaults to `1000`
and must be within the range `[1, 10000]`.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptProfilerService#ServerStart) · [Exact member record](../../../Records/Members/d3c005dd252cde207dbb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
