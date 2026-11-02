---
title: AnimationTrack.Priority — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationTrack/properties/AnimationTrack.Priority
owner: AnimationTrack
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationTrack.yaml
source_sha256: ec10cd0f8e13fc44e65dc673b504744493f8047b4c422f833f143931f7e5e899
member_sha256: b97521f92cb4a56ce163f2de91eab2152e4331e723a4950e207727c91127e9e6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationTrack.Priority — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationtrack) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationTrack.Priority: AnimationPriority
```

Sets the priority of an [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md). Depending on what this is
set to, playing multiple animations at once will look to this property to
figure out which [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) [Poses](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pose.md) should be played over
one another.

This property sets the priority of an [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md). Depending on
what this is set to, playing multiple animations at once will look to this
property to figure out which [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) poses should be played over
one another. It uses [AnimationPriority](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md) which has 7 priority levels:

1. [Action4](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md) (highest priority)
2. [Action3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md)
3. [Action2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md)
4. [Action](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md)
5. [Movement](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md)
6. [Idle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md)
7. [Core](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md) (lowest priority)

Properly set animation priorities, either through the
[Animation Editor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/animation/editor.md) or through this property,
allow multiple animations to be played without them clashing. Where two
playing animations direct the target to move the same limb in different
ways, the [AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) with the highest priority will show. If
both animations have the same priority, the weights of the tracks will be
used to combine the animations.

**Type:** `AnimationPriority` — [AnimationPriority](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnimationPriority.md)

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Animation"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Priority) · [Exact member record](../../../Records/Members/d43939ddbe67c877fea4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
