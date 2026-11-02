---
title: ScriptContext:GetCoverageStats — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptContext/methods/ScriptContext:GetCoverageStats
owner: ScriptContext
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptContext.yaml
source_sha256: 782d4dfaaf89b7ae2eba67e4d020456fe0f26a96701ae6edb8c8614ad6ecb9a9
member_sha256: d0b1e318457076b3b70bbe4624eddef1a2bc3ea2956260da8ef504527b1fa607
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptContext:GetCoverageStats — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptContext.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptcontext) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptContext:GetCoverageStats() -> Array
```

Returns code-coverage statistics for scripts marked by
[EnableCoverage()](EnableCoverage%20-%20method.md). Requires
`PluginOrOpenCloud` security.

Requires `PluginOrOpenCloud` security; not callable from experience
scripts. Returns an array of coverage results, one entry per tracked
script. Each entry is a table with a `Script` field (the script
[Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md)) and a `GetHits()` function. Calling `GetHits()` returns
two arrays: per-line hit counts, where `-1` marks a line that was never
executed or was excluded, and per-function records containing each
function's `Name`, `Line`, and `Hits`.

Like [ScriptContext:EnableCoverage()](EnableCoverage%20-%20method.md), this method raises an error
if coverage collection is not enabled.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of per-script coverage tables, each with a `Script` field and
a `GetHits` function for retrieving line and function hit counts.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptContext#GetCoverageStats) · [Exact member record](../../../Records/Members/b51ad8616e5e4b3b6ac6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
