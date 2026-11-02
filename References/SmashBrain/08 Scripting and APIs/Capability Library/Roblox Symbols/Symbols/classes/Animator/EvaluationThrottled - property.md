---
title: Animator.EvaluationThrottled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Animator/properties/Animator.EvaluationThrottled
owner: Animator
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Animator.yaml
source_sha256: 50007c07a12924dde194fcb57afdf95db1fab19d414b32b1e4c14338dfe6e46b
member_sha256: db5e45dbf184bf3c002a167ce87683d8a212415f25cce5f91597781207bbf67f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Animator.EvaluationThrottled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animator) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Animator.EvaluationThrottled: boolean
```

Indicates whether animation evaluation was throttled (skipped) this frame
for this [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md).

A read-only property that indicates whether animation evaluation was
throttled (skipped) on this frame. When `true`, the [Animator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md)
reused the pose from the previous frame instead of evaluating fresh
animation data.

This property is useful when layering procedural animation on top of
[Transform](../AnimationConstraint/Transform%20-%20property.md) — if evaluation was
throttled, applying procedural offsets would fight the stale pose and
should be skipped:

**Type:** `boolean`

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
  "thread_safety": "Safe",
  "category": "Behavior",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Animation"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Animator-EvaluationThrottled"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Animator#EvaluationThrottled) · [Exact member record](../../../Records/Members/27e5c11b6bce1b0638cb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
