---
title: RunService.RunState — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RunService/properties/RunService.RunState
owner: RunService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RunService.yaml
source_sha256: b522390159a1a4f16b748fd5db7c7d0d14973256d08ab3e26a4134f3d6d54adb
member_sha256: 6a3b89d74122169a97ee76253d12d415257e64fc2ddf04d4110597a79319c47a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RunService.RunState — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#runservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RunService.RunState: RunState
```

The current run state of the game's simulation.

An [RunState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunState.md) value that reflects whether the game's simulation is
stopped, running, or paused. Reading reports the current state; setting it
transitions the simulation, equivalent to [RunService:Run()](Run%20-%20method.md),
[RunService:Pause()](Pause%20-%20method.md), and [RunService:Stop()](Stop%20-%20method.md) for the
corresponding states. Defaults to [RunState.Stopped](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunState.md). Setting this
property requires `Plugin` security.

The state reported here backs the context methods on [RunService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md):
it is `Running` when [IsRunning()](IsRunning%20-%20method.md) returns
`true`, and `Stopped` when [IsEdit()](IsEdit%20-%20method.md) returns
`true`.

**Type:** `RunState` — [RunState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunState.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Basic",
    "PluginOrOpenCloud"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RunService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RunService#RunState) · [Exact member record](../../../Records/Members/a5134f0e9e3aa8dd2b70.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
