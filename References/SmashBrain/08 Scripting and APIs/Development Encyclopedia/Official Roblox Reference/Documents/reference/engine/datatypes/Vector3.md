---
title: Vector3 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Vector3.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Vector3

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector3.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a 3D value with a direction and magnitude.


The [Vector3](Vector3.md) data type represents a vector in 3D space, typically
used as a point in 3D space or the dimensions of a rectangular prism.
[Vector3](Vector3.md) supports basic component-based arithmetic operations (sum,
difference, product, and quotient) and these operations can be applied on the
left or right hand side to either another [Vector3](Vector3.md) or a number. It
also features methods for common vector operations, such as
[Cross()](Vector3.md) and [Dot()](Vector3.md).

Alternatively to [Vector3](Vector3.md), consider using the methods and properties
of the [vector](../libraries/vector.md) library.

Some example usages of [Vector3](Vector3.md) are the
[Position](../classes/BasePart.md), [Rotation](../classes/BasePart.md), and
[Size](../classes/BasePart.md) of parts, for example:

```lua
local part = Instance.new("Part")
part.Position = part.Position + Vector3.new(5, 2, 10) -- Move part by (5, 2, 10)
print(part.Position) --> 5, 2, 10
```

[Vector3](Vector3.md) is also commonly used when constructing more complex 3D
data types such as [CFrame](CFrame.md). Many of these data types' methods will
use a [Vector3](Vector3.md) within their parameters, such as
[CFrame:PointToObjectSpace()](CFrame.md).


## Constructors

### Vector3.new

Returns a new [Vector3](Vector3.md) from the given `x`, `y`, and `z`
components.


Returns a new [Vector3](Vector3.md) using the given `x`, `y`, and `z`
components.


**Parameters**

- x (`number`): The x-axis component of the vector.


- y (`number`): The y-axis component of the vector.


- z (`number`): The z-axis component of the vector.


### Vector3.FromNormalId

Returns a new [Vector3](Vector3.md) in the given direction.


Returns a unit [Vector3](Vector3.md) pointing in the direction of the given
[NormalId](../enums/NormalId.md). For example, [NormalId.Top](../enums/NormalId.md) returns `(0, 1, 0)` and
[NormalId.Front](../enums/NormalId.md) returns `(0, 0, -1)`.

```lua
print(Vector3.FromNormalId(Enum.NormalId.Right)) --> 1, 0, 0
print(Vector3.FromNormalId(Enum.NormalId.Left))  --> -1, 0, 0
```


**Parameters**

- normal (`NormalId`): The [NormalId](../enums/NormalId.md) specifying the face direction to convert into a
unit vector.


### Vector3.FromAxis

Returns a new [Vector3](Vector3.md) for the given axis.


Returns a unit [Vector3](Vector3.md) for the given [Axis](../enums/Axis.md). The mapping
is [Axis.X](../enums/Axis.md) to `(1, 0, 0)`, [Axis.Y](../enums/Axis.md) to `(0, 1, 0)`, and
[Axis.Z](../enums/Axis.md) to `(0, 0, 1)`.

```lua
print(Vector3.FromAxis(Enum.Axis.X)) --> 1, 0, 0
print(Vector3.FromAxis(Enum.Axis.Z)) --> 0, 0, 1
```


**Parameters**

- axis (`Axis`): The [Axis](../enums/Axis.md) specifying which coordinate axis to convert into a
unit vector.


## Constants

### Vector3.zero

A [Vector3](Vector3.md) with a magnitude of `0`.


A [Vector3](Vector3.md) with a magnitude of `0`.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.zero)  --> 0, 0, 0
```


**Type:** Vector3

### Vector3.one

A [Vector3](Vector3.md) with a value of `1` on every axis.


A [Vector3](Vector3.md) with a value of `1` on every axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.one)  --> 1, 1, 1
```


**Type:** Vector3

### Vector3.xAxis

A [Vector3](Vector3.md) with a value of `1` on the **X** axis.


A [Vector3](Vector3.md) with a value of `1` on the **X** axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.xAxis)  --> 1, 0, 0
```


**Type:** Vector3

### Vector3.yAxis

A [Vector3](Vector3.md) with a value of `1` on the **Y** axis.


A [Vector3](Vector3.md) with a value of `1` on the **Y** axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.yAxis)  --> 0, 1, 0
```


**Type:** Vector3

### Vector3.zAxis

A [Vector3](Vector3.md) with a value of `1` on the **Z** axis.


A [Vector3](Vector3.md) with a value of `1` on the **Z** axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.zAxis)  --> 0, 0, 1
```


**Type:** Vector3

## Properties

### Vector3.zero

A [Vector3](Vector3.md) with a magnitude of `0`.


A [Vector3](Vector3.md) with a magnitude of `0`.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.zero) --> 0, 0, 0
```


**Type:** Vector3

### Vector3.one

A [Vector3](Vector3.md) with a value of `1` on every axis.


A [Vector3](Vector3.md) with a value of `1` on every axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.one)  --> 1, 1, 1
```


**Type:** Vector3

### Vector3.xAxis

A [Vector3](Vector3.md) with a value of `1` on the **X** axis.


A [Vector3](Vector3.md) with a value of `1` on the **X** axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.xAxis)  --> 1, 0, 0
```


**Type:** Vector3

### Vector3.yAxis

A [Vector3](Vector3.md) with a value of `1 `on the **Y** axis.


A [Vector3](Vector3.md) with a value of `1` on the **Y** axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.yAxis)  --> 0, 1, 0
```


**Type:** Vector3

### Vector3.zAxis

A [Vector3](Vector3.md) with a value of `1` on the **Z** axis.


A [Vector3](Vector3.md) with a value of `1` on the **Z** axis.

This API member is a **constant**, and must be accessed through the
[Vector3](Vector3.md) global as opposed to an individual [Vector3](Vector3.md)
object.

```lua
print(Vector3.zAxis)  --> 0, 0, 1
```


**Type:** Vector3

### Vector3.X

The **X** coordinate of the [Vector3](Vector3.md).


The **X** coordinate of the [Vector3](Vector3.md). In world space, this axis
corresponds to the left-right (east-west) direction.


**Type:** number

### Vector3.Y

The **Y** coordinate of the [Vector3](Vector3.md).


The **Y** coordinate of the [Vector3](Vector3.md). In world space, this axis
corresponds to the up-down (vertical) direction.


**Type:** number

### Vector3.Z

The **Z** coordinate of the [Vector3](Vector3.md).


The **Z** coordinate of the [Vector3](Vector3.md). In world space, this axis
corresponds to the north-south (forward-back) direction.


**Type:** number

### Vector3.Magnitude

The length of the [Vector3](Vector3.md).


The length (magnitude) of the [Vector3](Vector3.md), computed as
`math.sqrt(X^2 + Y^2 + Z^2)`. This is useful for comparing distances or
determining how far a point is from the origin.

```lua
local v = Vector3.new(3, 4, 0)
print(v.Magnitude) --> 5
```


**Type:** number

### Vector3.Unit

A normalized copy of the [Vector3](Vector3.md) - one that has the same
direction as the original but a magnitude of `1`.


A normalized copy of the [Vector3](Vector3.md) — one that has the same
direction as the original but a magnitude of `1`. This is useful when you
need only the direction of a vector without its length, for example to get
a movement direction regardless of speed.

If the vector has a magnitude of `0` (i.e. all components are zero), the
resulting `Unit` vector will have `NaN` components. Check
[Magnitude](Vector3.md) before using `Unit` when the vector
may be zero-length.

```lua
local v = Vector3.new(3, 4, 0)
print(v.Unit)      --> 0.6, 0.8, 0
print(v.Unit.Magnitude) --> 1
```


**Type:** Vector3

## Methods

### Vector3:Abs

Returns a new vector from the absolute values of the original's
components.


Returns a new vector from the absolute values of the original's
components. For example, a vector of `(-2, 4, -6)` returns a vector of
`(2, 4, 6)`.


**Returns**

- result (`Vector3`): 

### Vector3:Ceil

Returns a new vector from the ceiling of the original's components.


Returns a new vector from the ceiling of the original's components. For
example, a vector of `(-2.6, 5.1, 8.8)` returns a vector of `(-2, 6, 9)`.


**Returns**

- result (`Vector3`): 

### Vector3:Floor

Returns a new vector from the floor of the original's components.


Returns a new vector from the floor of the original's components. For
example, a vector of `(-2.6, 5.1, 8.8)` returns a vector of `(-3, 5, 8)`.


**Returns**

- result (`Vector3`): 

### Vector3:Sign

Returns a new vector from the sign (-1, 0, or 1) of the original's
components.


Returns a new vector from the sign (-1, 0, or 1) of the original's
components. For example, a vector of `(-2.6, 5.1, 0)` returns a vector of
`(-1, 1, 0)`.


**Returns**

- result (`Vector3`): 

### Vector3:Cross

Returns the cross product of the two vectors.


Returns the cross product of this vector and `other`. The resulting vector
is perpendicular to both input vectors and has a magnitude equal to the
area of the parallelogram they span. The direction follows the right-hand
rule: if you curl the fingers of your right hand from `self` toward
`other`, your thumb points in the direction of the result.

The cross product is commonly used to find normals to surfaces, determine
the axis of rotation between two directions, and test whether two vectors
are parallel (cross product of parallel vectors is the zero vector).

```lua
local a = Vector3.new(1, 0, 0)
local b = Vector3.new(0, 1, 0)
print(a:Cross(b)) --> 0, 0, 1
print(b:Cross(a)) --> 0, 0, -1
```


**Parameters**

- other (`Vector3`): The other [Vector3](Vector3.md) to compute the cross product with.


**Returns**

- result (`Vector3`): 

### Vector3:Angle

Returns the angle in radians between the two vectors. If you provide an
axis, it determines the sign of the angle.


Returns the angle in radians between this vector and `other`. The input
vectors do not need to be unit vectors. Without an `axis` argument, the
returned angle is always in the range `[0, math.pi]` (unsigned).

If you provide an `axis` [Vector3](Vector3.md), the returned angle is signed:
positive when the rotation from `self` to `other` follows the right-hand
rule around `axis`, and negative otherwise. The signed result is in the
range `[-math.pi, math.pi]`. The `axis` is used only to determine the
sign; the plane of rotation is still defined by `self` and `other`.

```lua
local a = Vector3.new(1, 0, 0)
local b = Vector3.new(0, 1, 0)
print(a:Angle(b))                         --> 1.5707963... (pi/2)
print(a:Angle(b, Vector3.new(0, 0, 1)))   --> 1.5707963... (positive, CCW about +Z)
print(b:Angle(a, Vector3.new(0, 0, 1)))   --> -1.5707963... (negative, CW about +Z)
```


**Parameters**

- other (`Vector3`): The [Vector3](Vector3.md) to measure the angle to.


- axis (`Vector3`): An optional [Vector3](Vector3.md) used to determine the sign of the angle
via the right-hand rule.


**Returns**

- result (`number`): 

### Vector3:Dot

Returns a scalar dot product of the two vectors.


Returns the scalar dot product of this vector and `other`, computed as
`self.X * other.X + self.Y * other.Y + self.Z * other.Z`.

The dot product is useful for determining the relationship between two
directions: it equals the product of their magnitudes multiplied by the
cosine of the angle between them. For unit vectors, a result of `1` means
they point in the same direction, `0` means they are perpendicular, and
`-1` means they point in opposite directions.

```lua
local a = Vector3.new(1, 0, 0)
local b = Vector3.new(0, 1, 0)
print(a:Dot(b)) --> 0

local c = Vector3.new(1, 2, 3)
local d = Vector3.new(4, 5, 6)
print(c:Dot(d)) --> 32
```


**Parameters**

- other (`Vector3`): The [Vector3](Vector3.md) to compute the dot product with.


**Returns**

- result (`number`): 

### Vector3:FuzzyEq

Returns `true` if the difference between the squared magnitude of the two
vectors is within `epsilon`. `epsilon` is scaled relative to the
magnitude, rather than an absolute epsilon.


Returns `true` if the two vectors are approximately equal within the
tolerance defined by `epsilon`. The comparison is performed per-component
using a hybrid epsilon that scales relative to the magnitude of each
component, making it suitable for both small and large values. The default
`epsilon` of `0.00001` (1e-5) works well for most cases.

```lua
local a = Vector3.new(1, 2, 3)
local b = Vector3.new(1.000001, 2, 3)
print(a:FuzzyEq(b))        --> true  (within default epsilon)
print(a:FuzzyEq(b, 1e-8))  --> false (tighter tolerance)
```


**Parameters**

- other (`Vector3`): The [Vector3](Vector3.md) to compare against.


- epsilon (`number`): The tolerance threshold for the comparison, scaled relative to the
component magnitudes.


**Returns**

- result (`bool`): 

### Vector3:Lerp

Returns a [Vector3](Vector3.md) linearly interpolated between this
[Vector3](Vector3.md) and the given goal by the given alpha.


Returns a [Vector3](Vector3.md) linearly interpolated between this
[Vector3](Vector3.md) and the given `goal` [Vector3](Vector3.md) by the fraction
`alpha`. Note that `alpha` is **not** limited to the range `[0, 1]`.


**Parameters**

- goal (`Vector3`): The target [Vector3](Vector3.md) to interpolate toward.


- alpha (`number`): The interpolation fraction, typically between 0 (returns self) and 1
(returns goal), but not clamped.


**Returns**

- result (`Vector3`): 

### Vector3:Max

Returns a [Vector3](Vector3.md) with each component as the highest among the
respective components of both provided [Vector3](Vector3.md) objects.


Returns a [Vector3](Vector3.md) with each component as the highest among the
respective components of both provided [Vector3](Vector3.md) objects.

```lua
local a = Vector3.new(1, 2, 1)
local b = Vector3.new(2, 1, 2)

print(a:Max(b))  --> Vector3.new(2, 2, 2)
```


**Parameters**

- vector (`Vector3`): The [Vector3](Vector3.md) to compare component-wise against.


**Returns**

- result (`Vector3`): 

### Vector3:Min

Returns a [Vector3](Vector3.md) with each component as the lowest among the
respective components of both provided [Vector3](Vector3.md) objects.


Returns a [Vector3](Vector3.md) with each component as the lowest among the
respective components of both provided [Vector3](Vector3.md) objects.

```lua
local a = Vector3.new(1, 2, 1)
local b = Vector3.new(2, 1, 2)

print(a:Min(b))  --> Vector3.new(1, 1, 1)
```


**Parameters**

- vector (`Vector3`): The [Vector3](Vector3.md) to compare component-wise against.


**Returns**

- result (`Vector3`): 

## Math Operations

### +

Produces a [Vector3](Vector3.md) by adding each component of the first vector
to the corresponding component of the second.


Produces a [Vector3](Vector3.md) by adding each component of the first vector
to the corresponding component of the second.


**Operation:** +

**Type A:** Vector3

**Type B:** Vector3

**Return Type:** Vector3

### -

Produces a [Vector3](Vector3.md) by subtracting each component of the second
vector from the corresponding component of the first.


Produces a [Vector3](Vector3.md) by subtracting each component of the second
vector from the corresponding component of the first.


**Operation:** -

**Type A:** Vector3

**Type B:** Vector3

**Return Type:** Vector3

### *

Produces a [Vector3](Vector3.md) by multiplying each component of the first
vector by the corresponding component of the second.


Produces a [Vector3](Vector3.md) by multiplying each component of the first
vector by the corresponding component of the second.


**Operation:** *

**Type A:** Vector3

**Type B:** Vector3

**Return Type:** Vector3

### /

Produces a [Vector3](Vector3.md) by dividing each component of the first
vector by the corresponding component of the second.


Produces a [Vector3](Vector3.md) by dividing each component of the first
vector by the corresponding component of the second.


**Operation:** /

**Type A:** Vector3

**Type B:** Vector3

**Return Type:** Vector3

### //

Produces a [Vector3](Vector3.md) by **floor dividing** each component of the
first vector by the corresponding component of the second.


Produces a [Vector3](Vector3.md) by **floor dividing** each component of the
first vector by the corresponding component of the second.


**Operation:** //

**Type A:** Vector3

**Type B:** Vector3

**Return Type:** Vector3

### *

Produces a [Vector3](Vector3.md) by multiplying each component of the
provided vector by the number.


Produces a [Vector3](Vector3.md) by multiplying each component of the
provided vector by the number.


**Operation:** *

**Type A:** Vector3

**Type B:** number

**Return Type:** Vector3

### /

Produces a [Vector3](Vector3.md) by dividing each component of the provided
vector by the number.


Produces a [Vector3](Vector3.md) by dividing each component of the provided
vector by the number.


**Operation:** /

**Type A:** Vector3

**Type B:** number

**Return Type:** Vector3

### //

Produces a [Vector3](Vector3.md) by **floor dividing** each component of the
provided vector by the number.


Produces a [Vector3](Vector3.md) by **floor dividing** each component of the
provided vector by the number.


**Operation:** //

**Type A:** Vector3

**Type B:** number

**Return Type:** Vector3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#vector3) — 32 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
