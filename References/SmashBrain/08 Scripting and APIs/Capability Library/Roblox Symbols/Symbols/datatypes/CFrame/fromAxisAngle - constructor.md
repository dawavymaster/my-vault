---
title: CFrame.fromAxisAngle — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/CFrame/constructors/CFrame.fromAxisAngle
owner: CFrame
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/CFrame.yaml
source_sha256: 42e0818ffb5475328f8b91d624100cfb8edea75840648bf272bb4000c449c1fb
member_sha256: 506cf33e3f33fb1535afca484c330c7f4e185e9cb9a01317d997eca59d634503
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CFrame.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CFrame.fromAxisAngle — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) · [Owner symbol route](../../../Routes/Datatypes.md#cframe) · [Symbol home](../../../INDEX.md)

### Declaration

```text
CFrame.fromAxisAngle(v: Vector3, r: number)
```

Returns a rotated [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) from a unit [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) and a
rotation in radians.

Returns a [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) rotated `r` radians around the axis `v`. The
axis vector is normalized internally, so it does not need to be unit
length. The resulting [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) has no translation (position is
`(0, 0, 0)`). A positive angle represents a counter-clockwise rotation
when looking from the tip of the axis vector toward the origin (right-hand
rule).

```lua
-- Rotate 90 degrees around the Y axis
local cf = CFrame.fromAxisAngle(Vector3.yAxis, math.rad(90))
```

### Parameters

**v** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The axis of rotation (normalized internally).

**r** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The rotation angle in radians.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CFrame.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/CFrame#fromAxisAngle) · [Exact member record](../../../Records/Members/bc53a861903638e0b1ad.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
