---
title: Vector3int16.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Vector3int16/constructors/Vector3int16.new
owner: Vector3int16
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Vector3int16.yaml
source_sha256: 123b078a73481b3d742a2d1cec62bf421c6ae2c1342e785617623eba778ec6ec
member_sha256: ec7201ddc69f52b2a0ab25f2a28cae41b41ee6ea7102c18c62b7cf859faef6e0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3int16.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Vector3int16.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) · [Owner symbol route](../../../Routes/Datatypes.md#vector3int16) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Vector3int16.new(x: number, y: number, z: number)
```

Returns a new [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) from the given x, y, and z
components.

Returns a new [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) from the given x, y and z
components. Non-integer components are rounded down.

The components must fall within the range [-2<sup>15</sup>,
2<sup>15</sup>). If outside this range, integer overflow may occur. For
example, providing 32,768 (equal to 2<sup>15</sup>) as a component
overflows the 16-bit integer, and so the component will be -32,768 (equal
to -2<sup>15</sup>) instead.

### Parameters

**x** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The x-coordinate of the vector, rounded down to a signed 16-bit
integer.

**y** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The y-coordinate of the vector, rounded down to a signed 16-bit
integer.

**z** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The z-coordinate of the vector, rounded down to a signed 16-bit
integer.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3int16.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Vector3int16#new) · [Exact member record](../../../Records/Members/8b5a009c8ae00c3ae539.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
