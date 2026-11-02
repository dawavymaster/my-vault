---
title: KeyframeSequence:AddKeyframe — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/KeyframeSequence/methods/KeyframeSequence:AddKeyframe
owner: KeyframeSequence
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/KeyframeSequence.yaml
source_sha256: 56dc6ecf47087e71229941f6e3407edf1a613bfc778a233108c913ade0a3f046
member_sha256: 04c82917275aaf4a675a8ca15ce4420ef513047d20409d1695b6f464535dedda
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequence.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# KeyframeSequence:AddKeyframe — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#keyframesequence) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md).

### Declaration

```text
KeyframeSequence:AddKeyframe(keyframe: Instance) -> ()
```

Adds a [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) to the [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) by parenting it to
the [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md).

This method adds a [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) to the [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) by
parenting it to the [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md). It is functionally identical
to setting the keyframe's [Instance.Parent](../Instance/Parent%20-%20property.md) to the
[KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md).

Note that this method will not error when called with an instance other
than a [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) as the `keyframe` parameter and will parent it
successfully.

### Parameters

**keyframe** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Keyframe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Keyframe.md) to be added.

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
    "Animation"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "KeyframeSequence-Instantiation"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/KeyframeSequence.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/KeyframeSequence#AddKeyframe) · [Exact member record](../../../Records/Members/f6f72120228fbbe37709.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
