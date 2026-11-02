---
title: RaycastParams.SizeGradient — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RaycastParams/properties/RaycastParams.SizeGradient
owner: RaycastParams
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RaycastParams.yaml
source_sha256: a4a683b8851e167877972d29ffcc1a662d0175ed2bad3edbc87efd82261a18a0
member_sha256: 9e612886cb26b320f6eca0fa31dde2662962108bcccc7910d9d176d5323d5cde
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RaycastParams.SizeGradient — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md) · [Owner symbol route](../../../Routes/Datatypes.md#raycastparams) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RaycastParams.SizeGradient: number
```

Scales the cast shape over the length of the cast, tapering the swept
volume.

Scales the cast shape over the length of the cast. Must be finite and
greater than or equal to `-1`. Defaults to `0`, which casts the shape at a
constant size.

The shape starts at its original size and is scaled by `1 + SizeGradient`
by the end of the cast, interpolating in between. A `SizeGradient` of
`0.5` finishes the cast 50% larger, `-0.5` finishes it at half size, and
`-1` shrinks it away entirely.

`SizeGradient` scales the shape's own size, not
[Margin](Margin%20-%20property.md), so a cast with both keeps its
margin at a constant width along the way. [WorldRoot:Spherecast()](../../classes/WorldRoot/Spherecast%20-%20method.md)
is the exception: radius and margin are one and the same for a sphere, so
both scale together.

**Type:** `number`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": null,
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams#SizeGradient) · [Exact member record](../../../Records/Members/f485a04a83b0a6771561.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
