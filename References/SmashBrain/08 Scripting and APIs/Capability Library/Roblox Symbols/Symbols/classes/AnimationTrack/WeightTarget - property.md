---
title: AnimationTrack.WeightTarget — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationTrack/properties/AnimationTrack.WeightTarget
owner: AnimationTrack
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationTrack.yaml
source_sha256: ec10cd0f8e13fc44e65dc673b504744493f8047b4c422f833f143931f7e5e899
member_sha256: 64fc237e487b4419fd446a0b0f32cbf45ec60d7d9c80e4e560a594d1592c5bd5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationTrack.WeightTarget — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationtrack) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationTrack.WeightTarget: float
```

Read-only property that gives the current weight of the
[AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md).

This read-only property gives the current weight of the
[AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md). It has a default value of `1` and is set when
[AnimationTrack:Play()](Play%20-%20method.md), [AnimationTrack:Stop()](Stop%20-%20method.md) or
[AnimationTrack:AdjustWeight()](AdjustWeight%20-%20method.md) is called. When weight is set in an
[AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) it does not change instantaneously but moves from
[AnimationTrack.WeightCurrent](WeightCurrent%20-%20property.md) to
[AnimationTrack.WeightTarget](WeightTarget%20-%20property.md). The time it takes to do this is
determined by the `fadeTime` parameter given when the animation is played,
or the weight is adjusted.

[AnimationTrack.WeightCurrent](WeightCurrent%20-%20property.md) can be checked against
[AnimationTrack.WeightTarget](WeightTarget%20-%20property.md) to see if the desired weight has been
reached. Note that these values should not be checked for equality with
the `==` operator, as both of these values are floats. To see if
[AnimationTrack.WeightCurrent](WeightCurrent%20-%20property.md) has reached the target weight, it is
recommended to see if the distance between those values is sufficiently
small.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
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
    "Animation"
  ],
  "simulationAccess": true
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AnimationWeight"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#WeightTarget) · [Exact member record](../../../Records/Members/f286bdf11f79179b5739.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
