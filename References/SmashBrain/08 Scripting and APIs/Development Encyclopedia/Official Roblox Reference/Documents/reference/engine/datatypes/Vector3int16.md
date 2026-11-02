---
title: Vector3int16 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Vector3int16.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3int16.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Vector3int16

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3int16.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A Vector3 with signed 16-bit integers for components.


The [Vector3int16](Vector3int16.md) data type represents a vector in 3D space with a
**signed 16-bit integer** for its components. It is similar to
[Vector3](Vector3.md) in that it allows for the same arithmetic operations, but
it lacks commonly used vector functions.

[Vector3int16](Vector3int16.md) should **not** be confused with:

- [Vector3](Vector3.md), a **more precise** and complete implementation for 3D
  vectors.
- [Vector2int16](Vector2int16.md), a similar implementation for 2D vectors.

For each component:

- The **lower** bound is -2<sup>15</sup>, or **-32,768**.
- The **upper** bound is 2<sup>15</sup> &minus; 1, or **32,767**.

#### Converting to Vector3

To convert a [Vector3int16](Vector3int16.md) to a [Vector3](Vector3.md), construct a
[Vector3](Vector3.md) by passing each **component** of the
[Vector3int16](Vector3int16.md) to [Vector3.new()](Vector3.md):

```lua
local vector3int16 = Vector3int16.new(1, 2, 3)
local vector3 = Vector3.new(vector3int16.X, vector3int16.Y, vector3int16.Z)
print(vector3)  --> 1, 2, 3
```

Do **not** pass an entire [Vector3int16](Vector3int16.md) to [Vector3.new()](Vector3.md),
as the constructor interprets a [Vector3int16](Vector3int16.md) as a `0` within its
parameters **without producing an error**. This can lead to silent logic
errors if you do something like:

```lua
local vector3int16 = Vector3int16.new(1, 2, 3)
local vector3 = Vector3.new(vector3int16)
print(vector3)  --> 0, 0, 0
```

#### Math Operations

The following math operations are valid for the [Vector3int16](Vector3int16.md) data
type. For all operations, be mindful of the bounds associated with signed
16-bit integers, described earlier.

<table>
  <thead>
    <tr>
      <td>Operation</td>
      <td>Description</td>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Datatype.Vector3int16</code>&nbsp;<code>+</code>&nbsp;<code>Datatype.Vector3int16</code></td>
      <td>Produces a <code>Datatype.Vector3int16</code> whose components are the sum of the operands' respective components.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector3int16</code>&nbsp;<code>-</code>&nbsp;<code>Datatype.Vector3int16</code></td>
      <td>Produces a <code>Datatype.Vector3int16</code> whose components are the difference of the operands' respective components.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector3int16</code>&nbsp;<code>*</code>&nbsp;<code>Datatype.Vector3int16</code></td>
      <td>Produces a <code>Datatype.Vector3int16</code> whose components are the product of the operands' respective components.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector3int16</code>&nbsp;<code>/</code>&nbsp;<code>Datatype.Vector3int16</code></td>
      <td>Produces a <code>Datatype.Vector3int16</code> whose components are the quotient of the operands' respective components. The results of the
    division are rounded down.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector3int16</code>&nbsp;<code>*</code>&nbsp;<code>number</code></td>
      <td>Produces a <code>Datatype.Vector3int16</code> whose components are the product of the respective <code>Datatype.Vector3int16</code> components and the number (factor). This operation is commutative.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector3int16</code>&nbsp;<code>/</code>&nbsp;<code>number</code></td>
      <td>Produces a <code>Datatype.Vector3int16</code> whose components are the quotient of the respective <code>Datatype.Vector3int16</code> components and the number (divisor). The results of the
    division are rounded toward zero.</td>
    </tr>
  </tbody>
</table>


## Constructors

### Vector3int16.new

Returns a new [Vector3int16](Vector3int16.md) from the given x, y, and z
components.


Returns a new [Vector3int16](Vector3int16.md) from the given x, y and z
components. Non-integer components are rounded down.

The components must fall within the range [-2<sup>15</sup>,
2<sup>15</sup>). If outside this range, integer overflow may occur. For
example, providing 32,768 (equal to 2<sup>15</sup>) as a component
overflows the 16-bit integer, and so the component will be -32,768 (equal
to -2<sup>15</sup>) instead.


**Parameters**

- x (`number`): The x-coordinate of the vector, rounded down to a signed 16-bit
integer.


- y (`number`): The y-coordinate of the vector, rounded down to a signed 16-bit
integer.


- z (`number`): The z-coordinate of the vector, rounded down to a signed 16-bit
integer.


## Properties

### Vector3int16.X

The x-coordinate of the [Vector3int16](Vector3int16.md).


The x-coordinate of the [Vector3int16](Vector3int16.md), also accessible in its
lower-case variant.


**Type:** number

### Vector3int16.Y

The y-coordinate of the [Vector3int16](Vector3int16.md).


The y-coordinate of the [Vector3int16](Vector3int16.md), also accessible in its
lower-case variant.


**Type:** number

### Vector3int16.Z

The z-coordinate of the [Vector3int16](Vector3int16.md).


The z-coordinate of the [Vector3int16](Vector3int16.md), also accessible in its
lower-case variant.


**Type:** number

## Math Operations

### +

Produces a [Vector3int16](Vector3int16.md) whose components are the sum of the
operands' respective components.


Produces a [Vector3int16](Vector3int16.md) whose components are the sum of the
operands' respective components. Be mindful of the bounds associated with
signed 16-bit integers, described earlier.


**Operation:** +

**Type A:** Vector3int16

**Type B:** Vector3int16

**Return Type:** Vector3int16

### -

Produces a [Vector3int16](Vector3int16.md) whose components are the difference of
the operands' respective components.


Produces a [Vector3int16](Vector3int16.md) whose components are the difference of
the operands' respective components. Be mindful of the bounds associated
with signed 16-bit integers, described earlier.


**Operation:** -

**Type A:** Vector3int16

**Type B:** Vector3int16

**Return Type:** Vector3int16

### *

Produces a [Vector3int16](Vector3int16.md) whose components are the product of the
operands' respective components.


Produces a [Vector3int16](Vector3int16.md) whose components are the product of the
operands' respective components. Be mindful of the bounds associated with
signed 16-bit integers, described earlier.


**Operation:** *

**Type A:** Vector3int16

**Type B:** Vector3int16

**Return Type:** Vector3int16

### /

Produces a [Vector3int16](Vector3int16.md) whose components are the quotient of
the operands' respective components. The results of the division are
rounded down.


Produces a [Vector3int16](Vector3int16.md) whose components are the quotient of
the operands' respective components. The results of the division are
rounded down. Be mindful of the bounds associated with signed 16-bit
integers, described earlier.


**Operation:** /

**Type A:** Vector3int16

**Type B:** Vector3int16

**Return Type:** Vector3int16

### *

Produces a [Vector3int16](Vector3int16.md) whose components are the product of the
respective [Vector3int16](Vector3int16.md) components and the number (factor).
This operation is commutative.


Produces a [Vector3int16](Vector3int16.md) whose components are the product of the
respective [Vector3int16](Vector3int16.md) components and the number (factor).
This operation is commutative. Be mindful of the bounds associated with
signed 16-bit integers, described earlier.


**Operation:** *

**Type A:** Vector3int16

**Type B:** number

**Return Type:** Vector3int16

### /

Produces a [Vector3int16](Vector3int16.md) whose components are the quotient of
the respective [Vector3int16](Vector3int16.md) components and the number
(divisor). The results of the division are rounded toward zero.


Produces a [Vector3int16](Vector3int16.md) whose components are the quotient of
the respective [Vector3int16](Vector3int16.md) components and the number
(divisor). The results of the division are rounded toward zero. Be mindful
of the bounds associated with signed 16-bit integers, described earlier.


**Operation:** /

**Type A:** Vector3int16

**Type B:** number

**Return Type:** Vector3int16

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#vector3int16) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
