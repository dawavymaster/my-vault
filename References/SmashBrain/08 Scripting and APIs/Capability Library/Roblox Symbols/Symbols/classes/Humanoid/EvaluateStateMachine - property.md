---
title: Humanoid.EvaluateStateMachine — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Humanoid/properties/Humanoid.EvaluateStateMachine
owner: Humanoid
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Humanoid.yaml
source_sha256: 4ec90505ba6101df9852aeb8962a735952cb4eb5bb58e65010858bca1f0a9ac8
member_sha256: 001bfa771e32aa5a457f3aca3ae5e1dbca2acb0c4f8309931ebabe7e97f688c0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Humanoid.EvaluateStateMachine — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoid) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Humanoid.EvaluateStateMachine: boolean
```

Used to disable the internal physics and state machine of the Humanoid.

Used to disable the internal physics and state machine of the `Humanoid`.

#### What does turning this off do?

- **No forces** - The humanoid will not apply forces to any of its parts.
  The humanoid will not move the character in any way.
- **No sensors** - The humanoid will not run any spatial queries to detect
  floors, ladders, or other obstacles (such as auto-jump).
- **No collision changes** - The humanoid will not alter the collision
  state of any of the character parts. By default, only the torso and head
  have [Part.CanCollide](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md) enabled.
- **No state transitions or replication** - The humanoid will not
  automatically update its state. You can still set humanoid state with a
  script, but it will not automatically replicate.

#### What does turning this off **not** do?

- **State events** - If manually setting humanoid states, the events for
  each of the humanoid's states and
  [StateChanged](StateChanged%20-%20event.md) will still fire, which means
  the Animate script will still receive them and animate the character
  based on its current humanoid state.
- **Appearance** - [HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md), clothes, accessories and
  other humanoid rendering behavior.
- **Camera and player scripts** - The humanoid is still linked to
  [Players](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Players.md) and camera scripts, which ensures the camera will
  continue to follow the [Humanoid.RootPart](RootPart%20-%20property.md).
- **Player input handling** - The [Humanoid.MoveDirection](MoveDirection%20-%20property.md) property
  will still be updated via the [Humanoid:Move()](Move%20-%20method.md) function and
  [PlayerScripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerScripts.md) for input.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AvatarBehavior"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#EvaluateStateMachine) · [Exact member record](../../../Records/Members/8e37a962466d1ce395f5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
