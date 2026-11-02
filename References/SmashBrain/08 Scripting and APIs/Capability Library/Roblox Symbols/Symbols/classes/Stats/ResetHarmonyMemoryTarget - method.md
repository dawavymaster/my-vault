---
title: Stats:ResetHarmonyMemoryTarget — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Stats/methods/Stats:ResetHarmonyMemoryTarget
owner: Stats
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Stats.yaml
source_sha256: 8a22b1eec1f9859a7ed1bca1216c63ba001e2bdf2d7f01c64c71a4f77176a156
member_sha256: 52ca6a03e233697d4ae2cd3458d9819bf71ebc5cf1d68c366fe4f41bfacc1a5b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Stats:ResetHarmonyMemoryTarget — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Stats.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stats) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Stats:ResetHarmonyMemoryTarget() -> ()
```

Internal-only. Restores the performance-control system's memory budget to
the values in effect before [Stats:SetHarmonyMemoryTarget()](SetHarmonyMemoryTarget%20-%20method.md) was
called.

Requires the `InternalTest` security capability; not callable from
ordinary scripts. Reverts the artificial memory budget applied by
[Stats:SetHarmonyMemoryTarget()](SetHarmonyMemoryTarget%20-%20method.md), restoring the memory-override
enable state and limit that were captured before the first call to
`SetHarmonyMemoryTarget()`. After this call, the performance-control
system resumes using the device's real available memory when making
dynamic-quality decisions.

### Parameters

The upstream declaration lists no parameters.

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
    "InternalTest"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Stats#ResetHarmonyMemoryTarget) · [Exact member record](../../../Records/Members/d12b5eec7a65ba3222a5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
