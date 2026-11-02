---
title: debug.profileend — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/debug/functions/debug.profileend
owner: debug
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/debug.yaml
source_sha256: b227a8b7d7ced3bbc19c0d0783ef66d70718d2d59a96ecb5763220939ed75554
member_sha256: 671dd168b196af6ee20e149847a05c82aac9c073de7253efa5aaecf490c154d4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# debug.profileend — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/debug.md) · [Owner symbol route](../../../Routes/Libraries.md#debug) · [Symbol home](../../../INDEX.md)

### Declaration

```text
debug.profileend() -> ()
```

Stops profiling for the most recent label that
[debug.profilebegin()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/debug.md) opened.

Stops profiling for the most recent
[MicroProfiler](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/performance-optimization/microprofiler/index.md) label
that [debug.profilebegin()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/debug.md) opened.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/debug#profileend) · [Exact member record](../../../Records/Members/06defb84a178a20a5479.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
