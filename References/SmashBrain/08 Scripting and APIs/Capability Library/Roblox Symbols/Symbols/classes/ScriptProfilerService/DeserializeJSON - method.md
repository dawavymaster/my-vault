---
title: ScriptProfilerService:DeserializeJSON — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptProfilerService/methods/ScriptProfilerService:DeserializeJSON
owner: ScriptProfilerService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptProfilerService.yaml
source_sha256: e1d3cff7c506c391969d8f38c1a38a53409c057b552acc1ab22bc6d3b19d3873
member_sha256: a7939b186f7c5433b871454fd5d9aac7d597ed772bcafcc2d6cca0f3c80614d1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptProfilerService:DeserializeJSON — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptProfilerService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptprofilerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptProfilerService:DeserializeJSON(jsonString: string?) -> Dictionary
```

Parses a script-profiling JSON string into a structured Luau table.

Converts the raw JSON produced by the profiler into a Luau table so the
results can be inspected programmatically rather than parsed by hand. The
returned table mirrors the profiling session, exposing entries such as its
version, session start and end times, categories, call nodes, and function
metadata.

An empty or non-object input yields no data.

### Parameters

**jsonString** — `string?` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The profiling data encoded as a JSON string, such as the value
delivered by [OnNewData](OnNewData%20-%20event.md).

### Returns

**Result 1** — `Dictionary`

A dictionary representing the parsed profiling data, including the
session's categories, call nodes, and function metadata.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptProfilerService#DeserializeJSON) · [Exact member record](../../../Records/Members/e3dcf99fc50bebf9c8de.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
