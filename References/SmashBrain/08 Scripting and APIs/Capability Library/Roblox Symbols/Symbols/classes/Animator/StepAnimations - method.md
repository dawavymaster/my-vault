---
title: Animator:StepAnimations — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Animator/methods/Animator:StepAnimations
owner: Animator
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Animator.yaml
source_sha256: 50007c07a12924dde194fcb57afdf95db1fab19d414b32b1e4c14338dfe6e46b
member_sha256: f00db1c74edff99cbfcb6dffc2301b66e664700420bcfd844d694c782d25b756
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Animator:StepAnimations — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animator.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animator) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Animator:StepAnimations(deltaTime: float) -> ()
```

Increments the [AnimationTrack.TimePosition](../AnimationTrack/TimePosition%20-%20property.md) of all playing
[AnimationTracks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) that are loaded onto the
`Animator`, applying the offsets to the model associated with the
`Animator`. For use in the command bar or by plugins only.

Increments the [AnimationTrack.TimePosition](../AnimationTrack/TimePosition%20-%20property.md) of all playing
[AnimationTracks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) that are loaded onto the
`Animator`, applying the offsets to the model associated with the
`Animator`. For use in the command bar or by plugins only.

The `deltaTime` parameter determines the number of seconds to increment on
the animation's progress. Typically this method will be called in a loop
to preview the length of an animation (see example).

Note that once animations have stopped playing, the model's joints will
need to be manually reset to their original positions (see example).

#### Access

This method requires Plugin-level security. It can only be called from the
Studio command bar or from a [Plugin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md). Regular [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) and
[LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) instances cannot call this method.

### Parameters

**deltaTime** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The amount of time in seconds animation playback is to be incremented.
by.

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
    "Animation",
    "PluginOrOpenCloud"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Animator-StepAnimations"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Animator.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Animator#StepAnimations) · [Exact member record](../../../Records/Members/c3d06f7f6ac3ec363956.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
