---
title: Vector3int16 operator / — operator
tags:
- roblox-symbol
- imported-reference
- operator
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Vector3int16/math_operations//
owner: Vector3int16
namespace: datatypes
kind: math_operations
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Vector3int16.yaml
source_sha256: 123b078a73481b3d742a2d1cec62bf421c6ae2c1342e785617623eba778ec6ec
member_sha256: c6ef4dd138ea0eac1a3d73d7a2bc7e29956261cf92232e35d5b71b39dd34ecc0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3int16.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Vector3int16 operator / — operator

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) · [Owner symbol route](../../../Routes/Datatypes.md#vector3int16) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
Vector3int16 / Vector3int16 -> Vector3int16
```

Produces a [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) whose components are the quotient of
the operands' respective components. The results of the division are
rounded down.

Produces a [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) whose components are the quotient of
the operands' respective components. The results of the division are
rounded down. Be mindful of the bounds associated with signed 16-bit
integers, described earlier.

**Type A:** `Vector3int16` — [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md)

**Type B:** `Vector3int16` — [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md)

**Return Type:** `Vector3int16` — [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "operation": "/",
  "tags": []
}
```

## Overload 2

### Declaration

```text
Vector3int16 / number -> Vector3int16
```

Produces a [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) whose components are the quotient of
the respective [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) components and the number
(divisor). The results of the division are rounded toward zero.

Produces a [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) whose components are the quotient of
the respective [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md) components and the number
(divisor). The results of the division are rounded toward zero. Be mindful
of the bounds associated with signed 16-bit integers, described earlier.

**Type A:** `Vector3int16` — [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md)

**Type B:** `number`

**Return Type:** `Vector3int16` — [Vector3int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3int16.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "operation": "/",
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3int16.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Vector3int16) · [Exact member record](../../../Records/Members/2e469434ba925d52626b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
