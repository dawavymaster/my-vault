---
title: Vector2int16 operator / — operator
tags:
- roblox-symbol
- imported-reference
- operator
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Vector2int16/math_operations//
owner: Vector2int16
namespace: datatypes
kind: math_operations
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Vector2int16.yaml
source_sha256: 668642168aa78f4e65b17ba83110be7f021e2bd6db531b021bd5f135fdc16d3c
member_sha256: 0f49f366b30b5632ada02db3e885eafce3b0c54673b81dc4be3571b7ca0def2c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2int16.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Vector2int16 operator / — operator

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md) · [Owner symbol route](../../../Routes/Datatypes.md#vector2int16) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
Vector2int16 / Vector2int16 -> Vector2int16
```

Produces a [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md) whose components are the quotient of
the operands' respective components.

Produces a [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md) whose components are the quotient of
the operands' respective components. The results of the division are
rounded down. Be mindful of the bounds associated with signed 16-bit
integers, described earlier.

**Type A:** `Vector2int16` — [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md)

**Type B:** `Vector2int16` — [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md)

**Return Type:** `Vector2int16` — [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md)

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
Vector2int16 / number -> Vector2int16
```

Produces a [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md) whose components are the quotient of
the respective [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md) components and the number
(divisor).

Produces a [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md) whose components are the quotient of
the respective [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md) components and the number
(divisor). The results of the division are rounded toward zero. Be mindful
of the bounds associated with signed 16-bit integers, described earlier.

**Type A:** `Vector2int16` — [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md)

**Type B:** `number`

**Return Type:** `Vector2int16` — [Vector2int16](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2int16.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2int16.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Vector2int16) · [Exact member record](../../../Records/Members/e2e3fe3fdc5b96ae9c4e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
