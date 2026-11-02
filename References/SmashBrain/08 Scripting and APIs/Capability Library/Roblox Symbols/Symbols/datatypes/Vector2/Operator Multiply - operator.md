---
title: Vector2 operator * — operator
tags:
- roblox-symbol
- imported-reference
- operator
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Vector2/math_operations/*
owner: Vector2
namespace: datatypes
kind: math_operations
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Vector2.yaml
source_sha256: 978d6231da7ec1f0a27e61f700d25b29d1d2bda6d21ec133ee200006c95bb00e
member_sha256: 6287e19c10fe6a6620866d77a4a7d8741b52ff6cf991cbebab2189999ee81530
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Vector2 operator * — operator

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) · [Owner symbol route](../../../Routes/Datatypes.md#vector2) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
Vector2 * Vector2 -> Vector2
```

Produces a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) with each component of the second multiplied
by the corresponding component of the first.

Produces a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) with each component of the second multiplied
by the corresponding component of the first (component-wise
multiplication, not a dot or cross product).

```lua
print(Vector2.new(2, 3) * Vector2.new(4, 5))  --> 8, 15
```

**Type A:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

**Type B:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

**Return Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "operation": "*",
  "tags": []
}
```

## Overload 2

### Declaration

```text
Vector2 * number -> Vector2
```

Produces a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) with each component multiplied by the
number.

Produces a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) with each component multiplied by the number
(scalar multiplication).

```lua
print(Vector2.new(2, 3) * 4)  --> 8, 12
```

**Type A:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

**Type B:** `number`

**Return Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "operation": "*",
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Vector2) · [Exact member record](../../../Records/Members/128d46b0bd8d0a26b7e9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
