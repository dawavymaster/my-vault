---
title: Motor6D.Transform — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Motor6D/properties/Motor6D.Transform
owner: Motor6D
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Motor6D.yaml
source_sha256: 950d1c225a065ca5cea63a4c9c8b348a94c504a10ea4b5a148a30bd951a61683
member_sha256: 3a7d7070d5a0e31da94876a360f45ab58b9001ed0efd63a722da8daa3c622f1e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor6D.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Motor6D.Transform — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#motor6d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Motor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor.md).

### Declaration

```text
Motor6D.Transform: CFrame
```

Describes the current animation offset of the [Motor6D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md) joint.

The internal [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) that is manipulated when a [Motor6D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md)
is being animated. It is recommended to use this property for custom
animations rather than [JointInstance.C0](../JointInstance/C0%20-%20property.md) and
[JointInstance.C1](../JointInstance/C1%20-%20property.md).

##### Timing

[Motor6D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md) transforms are not applied immediately, unlike updating
[C0](../JointInstance/C0%20-%20property.md) and [C1](../JointInstance/C1%20-%20property.md), but rather as
a batch in a parallel job after [RunService.PreSimulation](../RunService/PreSimulation%20-%20event.md),
immediately before physics steps. The deferred batch update is much more
efficient than many immediate updates.

If the [Motor6D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md) is part of an animated model with an
[Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md), then [Motor6D.Transform](Transform%20-%20property.md) will usually be
overwritten every frame by the [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md) after
[RunService.PreAnimation](../RunService/PreAnimation%20-%20event.md) and before
[RunService.PreSimulation](../RunService/PreSimulation%20-%20event.md).

**Type:** `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Physics"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor6D.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Motor6D#Transform) · [Exact member record](../../../Records/Members/8a2f2b2d229d7ed0a9b2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
