---
title: Vector2 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Vector2.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Vector2

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a 2D value with direction and magnitude.


The [Vector2](Vector2.md) data type represents a 2D value with direction and
magnitude. Some applications include GUI elements and 2D mouse positions.

#### Math Operations

The following math operations are valid for the [Vector2](Vector2.md) data type:

<table>
  <thead>
    <tr>
      <td>Operation</td>
      <td>Description</td>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Datatype.Vector2</code>&nbsp;<code>+</code>&nbsp;<code>Datatype.Vector2</code></td>
      <td>Produces a <code>Datatype.Vector2</code> with each component of the second added to the corresponding component of the first.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector2</code>&nbsp;<code>-</code>&nbsp;<code>Datatype.Vector2</code></td>
      <td>Produces a <code>Datatype.Vector2</code> with each component of the second subtracted from the corresponding component of the first.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector2</code>&nbsp;<code>*</code>&nbsp;<code>Datatype.Vector2</code></td>
      <td>Produces a <code>Datatype.Vector2</code> with each component of the second multiplied by the corresponding component of the first.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector2</code>&nbsp;<code>/</code>&nbsp;<code>Datatype.Vector2</code></td>
      <td>Produces a <code>Datatype.Vector2</code> with each component of the first divided by the corresponding component of the second.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector2</code>&nbsp;<code>*</code>&nbsp;<code>number</code></td>
      <td>Produces a <code>Datatype.Vector2</code> with each component multiplied by the number.</td>
    </tr>
    <tr>
      <td><code>Datatype.Vector2</code>&nbsp;<code>/</code>&nbsp;<code>number</code></td>
      <td>Produces a <code>Datatype.Vector2</code> with each component divided by the number.</td>
    </tr>
  </tbody>
</table>


## Constructors

### Vector2.new

Returns a [Vector2](Vector2.md) from the given x and y components.


Returns a [Vector2](Vector2.md) from the given x and y components. Both
parameters default to `0` if not provided.

```lua
local a = Vector2.new(3, 4)
print(a.X, a.Y)  --> 3  4

-- Omitted arguments default to 0
local b = Vector2.new()
print(b.X, b.Y)  --> 0  0
```


**Parameters**

- x (`number`): The x-coordinate of the new vector (defaults to 0).


- y (`number`): The y-coordinate of the new vector (defaults to 0).


## Constants

### Vector2.zero

A [Vector2](Vector2.md) with a magnitude of zero.


A [Vector2](Vector2.md) with a magnitude of zero.

This API member is a **constant**, and must be accessed through the
[Vector2](Vector2.md) global as opposed to an individual [Vector2](Vector2.md)
object.

```lua
print(Vector2.zero)  --> 0, 0
```


**Type:** Vector2

### Vector2.one

A [Vector2](Vector2.md) with a value of 1 on every axis.


A [Vector2](Vector2.md) with a value of 1 on every axis.

This API member is a **constant**, and must be accessed through the
[Vector2](Vector2.md) global as opposed to an individual [Vector2](Vector2.md)
object.

```lua
print(Vector2.one)  --> 1, 1
```


**Type:** Vector2

### Vector2.xAxis

A [Vector2](Vector2.md) with a value of 1 on the X axis.


A [Vector2](Vector2.md) with a value of 1 on the X axis.

This API member is a **constant**, and must be accessed through the
[Vector2](Vector2.md) global as opposed to an individual [Vector2](Vector2.md)
object.

```lua
print(Vector2.xAxis)  --> 1, 0
```


**Type:** Vector2

### Vector2.yAxis

A [Vector2](Vector2.md) with a value of 1 on the Y axis.


A [Vector2](Vector2.md) with a value of 1 on the Y axis.

This API member is a **constant**, and must be accessed through the
[Vector2](Vector2.md) global as opposed to an individual [Vector2](Vector2.md)
object.

```lua
print(Vector2.yAxis)  --> 0, 1
```


**Type:** Vector2

## Properties

### Vector2.X

The x-coordinate of the [Vector2](Vector2.md).


The x-coordinate of the [Vector2](Vector2.md), corresponding to the first
argument passed to [Vector2.new()](Vector2.md). This property is read-only.

```lua
local v = Vector2.new(3, 4)
print(v.X)  --> 3
```


**Type:** number

### Vector2.Y

The y-coordinate of the [Vector2](Vector2.md).


The y-coordinate of the [Vector2](Vector2.md), corresponding to the second
argument passed to [Vector2.new()](Vector2.md). This property is read-only.

```lua
local v = Vector2.new(3, 4)
print(v.Y)  --> 4
```


**Type:** number

### Vector2.Magnitude

The length of the [Vector2](Vector2.md).


The length (magnitude) of the [Vector2](Vector2.md), computed as
`math.sqrt(X^2 + Y^2)`. This property is read-only.

```lua
local v = Vector2.new(3, 4)
print(v.Magnitude)  --> 5
```


**Type:** number

### Vector2.Unit

A normalized copy of the [Vector2](Vector2.md).


A normalized copy of the [Vector2](Vector2.md) — one that has the same
direction as the original but a magnitude of 1. If the vector has zero
magnitude the result is undefined (contains `nan` values). This property
is read-only.

```lua
local v = Vector2.new(3, 4)
print(v.Unit)             --> 0.6, 0.8
print(v.Unit.Magnitude)   --> 1
```


**Type:** Vector2

## Methods

### Vector2:Cross

Returns the cross product of the two vectors.


Returns the 2D cross product of this vector with `other`, computed as
`self.X * other.Y - self.Y * other.X`. Unlike [Vector3:Cross()](Vector3.md)
which returns a vector, the 2D cross product returns a scalar representing
the signed magnitude of the perpendicular (Z) component. The result is
positive when `other` is counter-clockwise from `self`, negative when
clockwise, and zero when the vectors are parallel.

```lua
local a = Vector2.new(1, 0)
local b = Vector2.new(0, 1)
print(a:Cross(b))  -->  1
print(b:Cross(a))  --> -1
```


**Parameters**

- other (`Vector2`): The vector to compute the cross product against.


**Returns**

- result (`number`): The signed scalar magnitude of the perpendicular component, computed
as `self.X * other.Y - self.Y * other.X`.


### Vector2:Abs

Returns a new vector from the absolute values of the original's
components.


Returns a new vector from the absolute values of the original's
components. For example, a vector of `(-2, 4)` returns a vector of
`(2, 4)`.


**Returns**

- result (`Vector2`): A new vector whose components are the absolute values of the
original's components.


### Vector2:Ceil

Returns a new vector from the ceiling of the original's components.


Returns a new vector from the ceiling of the original's components. For
example, a vector of `(-2.6, 5.1)` returns a vector of `(-2, 6)`.


**Returns**

- result (`Vector2`): A new vector whose components are the ceiling (rounded up) of the
original's components.


### Vector2:Floor

Returns a new vector from the floor of the original's components.


Returns a new vector from the floor of the original's components. For
example, a vector of `(-2.6, 5.1)` returns a vector of `(-3, 5)`.


**Returns**

- result (`Vector2`): A new vector whose components are the floor (rounded down) of the
original's components.


### Vector2:Sign

Returns a new vector from the sign (-1, 0, or 1) of the original's
components.


Returns a new vector from the sign (-1, 0, or 1) of the original's
components. For example, a vector of `(-2.6, 5.1)` returns a vector of
`(-1, 1)`.


**Returns**

- result (`Vector2`): A new vector whose components are the sign (-1, 0, or 1) of the
original's components.


### Vector2:Angle

Returns the angle in radians between the two vectors.


Returns the angle in radians between the two vectors. Specify `true` for
the optional `isSigned` boolean if you want a signed angle. By default,
the method returns the absolute value. Signed angles are a negative when
going clockwise. Values are in the range `[0, pi]` for absolute angles and
`[-pi, pi]` for signed angles.


**Parameters**

- other (`Vector2`): The vector to measure the angle to.


- isSigned (`boolean`): Whether to return a signed angle (negative when clockwise) instead of
the absolute value.


**Returns**

- result (`number`): 

### Vector2:Dot

Returns a scalar dot product of the two vectors.


Returns the scalar dot product of this vector and `v`, computed as
`self.X * v.X + self.Y * v.Y`. The result equals the product of the two
magnitudes multiplied by the cosine of the angle between them. A positive
value means the vectors point in roughly the same direction; zero means
they are perpendicular; negative means they point in roughly opposite
directions.

```lua
local a = Vector2.new(1, 0)
local b = Vector2.new(0, 1)
print(a:Dot(b))  --> 0  (perpendicular)
print(a:Dot(a))  --> 1  (parallel, equal to Magnitude^2)
```


**Parameters**

- v (`Vector2`): The vector to compute the dot product with.


**Returns**

- result (`number`): 

### Vector2:Lerp

Returns a [Vector2](Vector2.md) linearly interpolated between this
[Vector2](Vector2.md) and the given goal by the given alpha.


Returns a [Vector2](Vector2.md) linearly interpolated between this
[Vector2](Vector2.md) and the given goal `v` by the fraction `alpha`, using
the formula `self + (v - self) * alpha`. An `alpha` of 0 returns `self`,
an `alpha` of 1 returns `v`, and values between 0 and 1 return a point in
between. Note that `alpha` is **not** clamped to `[0, 1]` — values outside
that range extrapolate beyond the two endpoints.

```lua
local a = Vector2.new(0, 0)
local b = Vector2.new(4, 8)
print(a:Lerp(b, 0.5))  --> 2, 4
```


**Parameters**

- v (`Vector2`): The goal vector to interpolate toward.


- alpha (`number`): The interpolation fraction, where 0 returns this vector and 1 returns
`v`.


**Returns**

- result (`Vector2`): 

### Vector2:Max

Returns a [Vector2](Vector2.md) with each component as the highest among the
respective components of the provided [Vector2](Vector2.md) objects.


Returns a [Vector2](Vector2.md) with each component as the highest among the
respective components of the provided [Vector2](Vector2.md) objects.

```lua
local a = Vector2.new(1, 2)
local b = Vector2.new(2, 1)

print(a:Max(b)) -- Vector2.new(2, 2)
```


**Parameters**

- others... (`Tuple`): One or more [Vector2](Vector2.md) objects to compare against.


**Returns**

- result (`Vector2`): 

### Vector2:Min

Returns a [Vector2](Vector2.md) with each component as the lowest among the
respective components of the provided [Vector2](Vector2.md) objects.


Returns a [Vector2](Vector2.md) with each component as the lowest among the
respective components of the provided [Vector2](Vector2.md) objects.

```lua
local a = Vector2.new(1, 2)
local b = Vector2.new(2, 1)

print(a:Min(b)) -- Vector2.new(1, 1)
```


**Parameters**

- others... (`Tuple`): One or more [Vector2](Vector2.md) objects to compare against.


**Returns**

- result (`Vector2`): 

### Vector2:FuzzyEq

Returns `true` if the X and Y components of the other [Vector2](Vector2.md)
are within epsilon units of each corresponding component of this
[Vector2](Vector2.md).


Returns `true` if the X and Y components of the other [Vector2](Vector2.md)
are within `epsilon` units of each corresponding component of this
[Vector2](Vector2.md). The comparison is per-component: both
`math.abs(self.X - other.X)` and `math.abs(self.Y - other.Y)` must be less
than or equal to `epsilon`. The optional `epsilon` parameter defaults to
`1e-5` (0.00001) and must be a positive value no greater than `0.1`.

```lua
local a = Vector2.new(1, 2)
local b = Vector2.new(1.000009, 2.000009)
print(a:FuzzyEq(b))           --> true  (within default 1e-5)
print(a:FuzzyEq(b, 0.000001)) --> false (tighter epsilon)
```


**Parameters**

- other (`Vector2`): The vector to compare against.


- epsilon (`number`): The maximum difference allowed for each component to still be
considered equal.


**Returns**

- result (`bool`): 

## Math Operations

### +

Produces a [Vector2](Vector2.md) with each component of the second added to
the corresponding component of the first.


Produces a [Vector2](Vector2.md) with each component of the second added to
the corresponding component of the first.

```lua
print(Vector2.new(1, 2) + Vector2.new(3, 4))  --> 4, 6
```


**Operation:** +

**Type A:** Vector2

**Type B:** Vector2

**Return Type:** Vector2

### -

Produces a [Vector2](Vector2.md) with each component of the second subtracted
from the corresponding component of the first.


Produces a [Vector2](Vector2.md) with each component of the second subtracted
from the corresponding component of the first.

```lua
print(Vector2.new(3, 4) - Vector2.new(1, 2))  --> 2, 2
```


**Operation:** -

**Type A:** Vector2

**Type B:** Vector2

**Return Type:** Vector2

### *

Produces a [Vector2](Vector2.md) with each component of the second multiplied
by the corresponding component of the first.


Produces a [Vector2](Vector2.md) with each component of the second multiplied
by the corresponding component of the first (component-wise
multiplication, not a dot or cross product).

```lua
print(Vector2.new(2, 3) * Vector2.new(4, 5))  --> 8, 15
```


**Operation:** *

**Type A:** Vector2

**Type B:** Vector2

**Return Type:** Vector2

### /

Produces a [Vector2](Vector2.md) with each component of the first divided by
the corresponding component of the second.


Produces a [Vector2](Vector2.md) with each component of the first divided by
the corresponding component of the second (component-wise division).

```lua
print(Vector2.new(8, 15) / Vector2.new(4, 5))  --> 2, 3
```


**Operation:** /

**Type A:** Vector2

**Type B:** Vector2

**Return Type:** Vector2

### *

Produces a [Vector2](Vector2.md) with each component multiplied by the
number.


Produces a [Vector2](Vector2.md) with each component multiplied by the number
(scalar multiplication).

```lua
print(Vector2.new(2, 3) * 4)  --> 8, 12
```


**Operation:** *

**Type A:** Vector2

**Type B:** number

**Return Type:** Vector2

### /

Produces a [Vector2](Vector2.md) with each component divided by the number.


Produces a [Vector2](Vector2.md) with each component divided by the number
(scalar division).

```lua
print(Vector2.new(8, 12) / 4)  --> 2, 3
```


**Operation:** /

**Type A:** Vector2

**Type B:** number

**Return Type:** Vector2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#vector2) — 22 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
