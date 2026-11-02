---
title: Stats:SetHarmonyMemoryTarget — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Stats/methods/Stats:SetHarmonyMemoryTarget
owner: Stats
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Stats.yaml
source_sha256: 8a22b1eec1f9859a7ed1bca1216c63ba001e2bdf2d7f01c64c71a4f77176a156
member_sha256: 551426bd42890b2ee3cb8d775e0a2d8ae893637c32c299e03d14a0d8d44f2868
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Stats:SetHarmonyMemoryTarget — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Stats.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stats) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Stats:SetHarmonyMemoryTarget(targetMB: int) -> ()
```

Internal-only. Overrides the performance-control system's memory budget
with a target value, in megabytes, for testing.

Requires the `InternalTest` security capability; not callable from
ordinary scripts. Forces the engine's dynamic performance-control system
to operate against an artificial memory budget of `targetMB` megabytes
instead of the device's real available memory, making it behave as though
only that much memory is available. This lets you test how dynamic quality
and memory reclamation respond under a chosen level of memory pressure.
The first call records the pre-override settings so that a later call to
[Stats:ResetHarmonyMemoryTarget()](ResetHarmonyMemoryTarget%20-%20method.md) can restore them.

### Parameters

**targetMB** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The memory budget to impose on the performance-control system, in
megabytes.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Stats#SetHarmonyMemoryTarget) · [Exact member record](../../../Records/Members/fbdb69a19fb250498b91.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
