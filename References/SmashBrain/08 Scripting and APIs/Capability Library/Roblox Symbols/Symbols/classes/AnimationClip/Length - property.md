---
title: AnimationClip.Length — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationClip/properties/AnimationClip.Length
owner: AnimationClip
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationClip.yaml
source_sha256: 165b2b7ecc1ec7e7d25270979fa7de357ff6aec3c8f736ef11b652c44440f08e
member_sha256: 170c8b7bdf0dbc68beb9f8eaaf7acaf734b45e2897c30d98e6e766d661967c9e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClip.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationClip.Length — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationclip) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationClip.Length: float
```

The length in seconds of this clip. Returns `0` until the animation has
fully loaded.

The read-only length, in seconds, of this [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md), computed
from the timing of the underlying animation data (its keyframes or
curves).

Because a clip's animation data may still be downloading when the property
is first accessed, `Length` returns `0` until the animation has fully
loaded. Poll for a non-zero value if you need the duration right away.

[AnimationTrack](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationTrack.md) instances load an [AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) when an
[Animation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Animation.md) is requested via its
[AnimationId](../Animation/AnimationId%20-%20property.md), and
[AnimationTrack.Length](../AnimationTrack/Length%20-%20property.md) reflects the underlying
[AnimationClip](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationClip.md) value.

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
    "can_save": true
  },
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationClip.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationClip#Length) · [Exact member record](../../../Records/Members/713f7572cb1895a9b10b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
