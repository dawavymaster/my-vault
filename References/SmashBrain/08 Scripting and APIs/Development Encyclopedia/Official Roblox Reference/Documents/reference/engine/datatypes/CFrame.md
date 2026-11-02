---
title: CFrame — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/CFrame.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CFrame.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CFrame

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CFrame.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A data type that represents both a 3D position and orientation.


The [CFrame](CFrame.md) data type, short for **coordinate frame**, describes a
3D position and orientation. It is made up of a **positional** component and a
**rotational** component and includes essential arithmetic operations for
working with 3D data on Roblox.

```lua
-- Create a CFrame at a certain position and Euler rotation
local cf = CFrame.new(0, 5, 0) * CFrame.fromEulerAngles(math.rad(45), 0, 0)
```

For an introduction to the [CFrame](CFrame.md) data type, see
[CFrames](../../../workspace/cframes.md).

#### Positional Component

The positional component is available as a [Vector3](Vector3.md). In addition,
the components of a [CFrame](CFrame.md) object's position are also available in
the [X](CFrame.md), [Y](CFrame.md) and [Z](CFrame.md)
properties like a [Vector3](Vector3.md).

#### Rotational Component

[CFrame](CFrame.md) stores 3D rotation data in a 3&times;3 **rotation matrix**.
These values are returned by the [CFrame:GetComponents()](CFrame.md) function
after the `x`, `y` and `z` positional values. This matrix is used internally
when doing calculations involving rotations, using **radians** as their unit
(for conversion from one to the other, use [math.rad()](../libraries/math.md) or
[math.deg()](https://create.roblox.com/docs/reference/engine/libraries/math.md%29). For more information on how the Roblox Engine performs
rotations, see [RotationOrder](../enums/RotationOrder.md).

The table below represents the components of a [CFrame](CFrame.md) object's
rotation matrix and their relationship with the available vector properties
such as [LookVector](CFrame.md) and
[RightVector](CFrame.md). Although the individual components
of the rotation matrix are rarely useful by themselves, the vector properties
which derive from them are much more useful.

<table>
  <thead>
    <tr>
      <th>XVector, RightVector</th>
      <th>YVector, UpVector</th>
      <th>ZVector, -LookVector<sup>&dagger;</sup></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>R00</td>
      <td>R01</td>
      <td>R02</td>
    </tr>
    <tr>
      <td>R10</td>
      <td>R11</td>
      <td>R12</td>
    </tr>
    <tr>
      <td>R20</td>
      <td>R21</td>
      <td>R22</td>
    </tr>
  </tbody>
</table>


<sup>&dagger;</sup> Unlike the others,
<code>Datatype.CFrame.LookVector|LookVector</code> represents the negated
column components. The <code>Datatype.CFrame.LookVector|LookVector</code> is
useful because many <code>Class.Instance|Instances</code> such as the
<code>Class.Camera|Camera</code> and <code>Class.Attachment|Attachments</code>
treat that vector as the direction the instance is pointing.



## Constructors

### CFrame.new

Returns a blank identity [CFrame](CFrame.md).


Creates an identity [CFrame](CFrame.md) with position `(0, 0, 0)` and no
rotation (identity rotation matrix). This is equivalent to
[CFrame.identity](CFrame.md).


### CFrame.new

Returns a [CFrame](CFrame.md) with no rotation with the position of the
provided [Vector3](Vector3.md).


Returns a [CFrame](CFrame.md) positioned at `pos` with no rotation (identity
rotation matrix). The orientation defaults to the identity, meaning the
local axes align with the world axes.


**Parameters**

- pos (`Vector3`): The 3D position for the new CFrame.


### CFrame.new

Returns a [CFrame](CFrame.md) with the position of the first
[Vector3](Vector3.md) and an orientation pointed toward the second.


Returns a new [CFrame](CFrame.md) located at `pos` and facing towards
`lookAt`, assuming that `(0, 1, 0)` is considered "up" in world space.

This constructor overload has been replaced by [CFrame.lookAt()](CFrame.md),
which accomplishes a similar goal. It remains for the sake of backward
compatibility.

At high pitch angles (around 82 degrees), you may experience numerical
instability. If this is an issue, or if you require a different "up"
vector, use [CFrame.fromMatrix()](CFrame.md) to more accurately construct
the [CFrame](CFrame.md). Additionally, if `lookAt` is directly above `pos`
(pitch angle of 90 degrees), the "up" vector switches to the X axis.


**Parameters**

- pos (`Vector3`): The world-space position of the CFrame.


- lookAt (`Vector3`): The world-space point the CFrame should face toward.


### CFrame.new

Returns a [CFrame](CFrame.md) with a position comprised of the provided `x`,
`y`, and `z` components.


Returns a [CFrame](CFrame.md) positioned at `(x, y, z)` with no rotation
(identity rotation matrix). This is equivalent to
`CFrame.new(Vector3.new(x, y, z))`.


**Parameters**

- x (`number`): The X component of the position.


- y (`number`): The Y component of the position.


- z (`number`): The Z component of the position.


### CFrame.new

Returns a [CFrame](CFrame.md) from position (`x`, `y`, `z`) and quaternion
(`qX`, `qY`, `qZ`, `qW`).


Returns a [CFrame](CFrame.md) from position (`x`, `y`, `z`) and quaternion
(`qX`, `qY`, `qZ`, `qW`). The quaternion is expected to be of unit length
to represent a valid rotation. If this isn't the case, the quaternion will
be normalized.


**Parameters**

- x (`number`): The X component of the position.


- y (`number`): The Y component of the position.


- z (`number`): The Z component of the position.


- qX (`number`): The X component of the quaternion rotation.


- qY (`number`): The Y component of the quaternion rotation.


- qZ (`number`): The Z component of the quaternion rotation.


- qW (`number`): The W (scalar) component of the quaternion rotation.


### CFrame.new

Returns a [CFrame](CFrame.md) from position (`x`, `y`, `z`) with an
orientation specified by the rotation matrix.


Creates a [CFrame](CFrame.md) from position (`x`, `y`, `z`) with an
orientation specified by the rotation matrix.

`[[R00 R01 R02] [R10 R11 R12] [R20 R21 R22]]`


**Parameters**

- x (`number`): The X component of the position.


- y (`number`): The Y component of the position.


- z (`number`): The Z component of the position.


- R00 (`number`): The row 1, column 1 element of the rotation matrix.


- R01 (`number`): The row 1, column 2 element of the rotation matrix.


- R02 (`number`): The row 1, column 3 element of the rotation matrix.


- R10 (`number`): The row 2, column 1 element of the rotation matrix.


- R11 (`number`): The row 2, column 2 element of the rotation matrix.


- R12 (`number`): The row 2, column 3 element of the rotation matrix.


- R20 (`number`): The row 3, column 1 element of the rotation matrix.


- R21 (`number`): The row 3, column 2 element of the rotation matrix.


- R22 (`number`): The row 3, column 3 element of the rotation matrix.


### CFrame.lookAt

Returns a [CFrame](CFrame.md) with the position of the first
[Vector3](Vector3.md) and an orientation pointed toward the second.


Returns a new [CFrame](CFrame.md) with the position of `at` and facing
towards `lookAt`, optionally specifying the upward direction (`up`) with a
default of `(0, 1, 0)`.


**Parameters**

- at (`Vector3`): The world-space position of the CFrame.


- lookAt (`Vector3`): The world-space point the CFrame should face toward.


- up (`Vector3`): The unit vector specifying the upward direction. Defaults to
`(0, 1, 0)`.


### CFrame.lookAlong

Returns a [CFrame](CFrame.md) with the position of the first
[Vector3](Vector3.md) and an orientation directed along the second.


Returns a new [CFrame](CFrame.md) with the position of `at` and facing along
`direction`, optionally specifying the upward direction (`up`) with a
default of `(0, 1, 0)`.

This constructor is equivalent to `CFrame.lookAt(at, at + direction)`.


**Parameters**

- at (`Vector3`): The world-space position of the CFrame.


- direction (`Vector3`): The direction the CFrame should face along.


- up (`Vector3`): The unit vector specifying the upward direction. Defaults to
`(0, 1, 0)`.


### CFrame.fromRotationBetweenVectors

Returns a [CFrame](CFrame.md) representing the orientation needed to rotate
from the first [Vector3](Vector3.md) to the second, with the position set to
zero.


Returns a [CFrame](CFrame.md) whose rotation represents the shortest-arc
rotation that aligns vector `from` with vector `to`. The input vectors do
not need to be unit length; they are normalized internally. The resulting
[CFrame](CFrame.md) has its position set to `(0, 0, 0)`.

```lua
-- Rotate a direction to face another direction
local from = Vector3.new(0, 1, 0)
local to = Vector3.new(1, 0, 0)
local cf = CFrame.fromRotationBetweenVectors(from, to)
print(cf * from) --> approximately (1, 0, 0)
```


**Parameters**

- from (`Vector3`): Vector representing the "from" direction.


- to (`Vector3`): Vector representing the "to" direction.


### CFrame.fromEulerAngles

Returns a rotated [CFrame](CFrame.md) from angles `rx`, `ry`, and `rz` in
radians. Rotations are applied in the optional [RotationOrder](../enums/RotationOrder.md) with a
default of `XYZ`.


Returns a rotated [CFrame](CFrame.md) from angles `rx`, `ry`, and `rz` in
radians. Rotations are applied in the optional [RotationOrder](../enums/RotationOrder.md) with a
default of `XYZ`, equivalent to:

```lua
local rx, ry, rz = math.rad(30), math.rad(45), math.rad(60)
local cframe = CFrame.fromEulerAngles(rx, 0, 0) -- X
               * CFrame.fromEulerAngles(0, ry, 0) -- Y
               * CFrame.fromEulerAngles(0, 0, rz) -- Z
local rx_out, ry_out, rz_out = cframe:ToEulerAnglesXYZ()
print(string.format("rx: %.2f, ry: %.2f, rz: %.2f", math.deg(rx_out), math.deg(ry_out), math.deg(rz_out))) --> rx: 30.00, ry: 45.00, rz: 60.00
```


**Parameters**

- rx (`number`): Rotation angle around the X axis in radians.


- ry (`number`): Rotation angle around the Y axis in radians.


- rz (`number`): Rotation angle around the Z axis in radians.


- order (`RotationOrder`): The order in which rotations are applied.


### CFrame.fromEulerAnglesXYZ

Returns a rotated [CFrame](CFrame.md) from angles `rx`, `ry`, and `rz` in
radians using [RotationOrder.XYZ](../enums/RotationOrder.md).


Returns a rotated [CFrame](CFrame.md) from angles `rx`, `ry`, and `rz` in
radians using [RotationOrder.XYZ](../enums/RotationOrder.md), equivalent to:

```lua
local rx, ry, rz = math.rad(30), math.rad(45), math.rad(60)
local cframe = CFrame.fromEulerAngles(rx, 0, 0) -- X
               * CFrame.fromEulerAngles(0, ry, 0) -- Y
               * CFrame.fromEulerAngles(0, 0, rz) -- Z
local rx_out, ry_out, rz_out = cframe:ToEulerAnglesXYZ()
print(string.format("rx: %.2f, ry: %.2f, rz: %.2f", math.deg(rx_out), math.deg(ry_out), math.deg(rz_out))) --> rx: 30.00, ry: 45.00, rz: 60.00
```


**Parameters**

- rx (`number`): Rotation angle around the X axis in radians.


- ry (`number`): Rotation angle around the Y axis in radians.


- rz (`number`): Rotation angle around the Z axis in radians.


### CFrame.fromEulerAnglesYXZ

Returns a rotated [CFrame](CFrame.md) from angles `rx`, `ry`, and `rz` in
radians using [RotationOrder.YXZ](../enums/RotationOrder.md).


Returns a rotated [CFrame](CFrame.md) from angles `rx`, `ry`, and `rz` in
radians using [RotationOrder.YXZ](../enums/RotationOrder.md), equivalent to:

```lua
local rx, ry, rz = math.rad(30), math.rad(45), math.rad(60)
local cframe = CFrame.fromEulerAngles(0, ry, 0) -- Y
               * CFrame.fromEulerAngles(rx, 0, 0) -- X
               * CFrame.fromEulerAngles(0, 0, rz) -- Z
local rx_out, ry_out, rz_out = cframe:ToEulerAnglesYXZ()
print(string.format("rx: %.2f, ry: %.2f, rz: %.2f", math.deg(rx_out), math.deg(ry_out), math.deg(rz_out))) --> rx: 30.00, ry: 45.00, rz: 60.00
```


**Parameters**

- rx (`number`): Rotation angle around the X axis in radians.


- ry (`number`): Rotation angle around the Y axis in radians.


- rz (`number`): Rotation angle around the Z axis in radians.


### CFrame.Angles

Equivalent to [fromEulerAnglesXYZ()](CFrame.md).


Equivalent to [fromEulerAnglesXYZ()](CFrame.md).


**Parameters**

- rx (`number`): Rotation angle around the X axis in radians.


- ry (`number`): Rotation angle around the Y axis in radians.


- rz (`number`): Rotation angle around the Z axis in radians.


### CFrame.fromOrientation

Equivalent to [fromEulerAnglesYXZ()](CFrame.md).


Equivalent to [fromEulerAnglesYXZ()](CFrame.md).


**Parameters**

- rx (`number`): Rotation angle around the X axis in radians.


- ry (`number`): Rotation angle around the Y axis in radians.


- rz (`number`): Rotation angle around the Z axis in radians.


### CFrame.fromAxisAngle

Returns a rotated [CFrame](CFrame.md) from a unit [Vector3](Vector3.md) and a
rotation in radians.


Returns a [CFrame](CFrame.md) rotated `r` radians around the axis `v`. The
axis vector is normalized internally, so it does not need to be unit
length. The resulting [CFrame](CFrame.md) has no translation (position is
`(0, 0, 0)`). A positive angle represents a counter-clockwise rotation
when looking from the tip of the axis vector toward the origin (right-hand
rule).

```lua
-- Rotate 90 degrees around the Y axis
local cf = CFrame.fromAxisAngle(Vector3.yAxis, math.rad(90))
```


**Parameters**

- v (`Vector3`): The axis of rotation (normalized internally).


- r (`number`): The rotation angle in radians.


### CFrame.fromMatrix

Returns a [CFrame](CFrame.md) from a translation and the columns of a
rotation matrix.


Returns a [CFrame](CFrame.md) from a translation and the columns of a
rotation matrix. If `vZ` is excluded, the third column is calculated as
`vX:Cross(vY).Unit`.


**Parameters**

- pos (`Vector3`): The 3D position of the [CFrame](CFrame.md).


- vX (`Vector3`): Equivalent to [RightVector](CFrame.md).


- vY (`Vector3`): Equivalent to [UpVector](CFrame.md).


- vZ (`Vector3`): Equivalent to -[LookVector](CFrame.md).


## Constants

### CFrame.identity

An identity [CFrame](CFrame.md) with no translation or rotation.


An identity [CFrame](CFrame.md) with no translation or rotation. This
property is a **constant** and must be accessed globally as opposed to
through an individual [CFrame](CFrame.md) object.


**Type:** CFrame

## Properties

### CFrame.identity

An identity [CFrame](CFrame.md) with no translation or rotation.


An identity [CFrame](CFrame.md) with no translation or rotation. This
property is a **constant** and must be accessed globally as opposed to
through an individual [CFrame](CFrame.md) object.


**Type:** CFrame

### CFrame.Position

The 3D position of the [CFrame](CFrame.md).


The positional component of the [CFrame](CFrame.md) as a [Vector3](Vector3.md).
Equivalent to `Vector3.new(cf.X, cf.Y, cf.Z)`.


**Type:** Vector3

### CFrame.Rotation

A copy of the [CFrame](CFrame.md) with no translation.


A copy of the [CFrame](CFrame.md) with the positional component set to
`(0, 0, 0)`, retaining only the rotational component. Useful for isolating
a [CFrame](CFrame.md) object's orientation independent of its position.


**Type:** CFrame

### CFrame.X

The **X** coordinate of the position.


The X component of the [CFrame](CFrame.md) object's world-space position.
Equivalent to `CFrame.Position.X`.


**Type:** number

### CFrame.Y

The **Y** coordinate of the position.


The Y component of the [CFrame](CFrame.md) object's world-space position.
Equivalent to `CFrame.Position.Y`.


**Type:** number

### CFrame.Z

The **Z** coordinate of the position.


The Z component of the [CFrame](CFrame.md) object's world-space position.
Equivalent to `CFrame.Position.Z`.


**Type:** number

### CFrame.LookVector

The forward-direction component of the [CFrame](CFrame.md) object's
orientation, equivalent to the negated form of
[ZVector](CFrame.md).


The forward-direction component of the [CFrame](CFrame.md) object's
orientation, equivalent to the negated [ZVector](CFrame.md)
or the negated third column of the rotation matrix.

```lua
local cf = CFrame.new(0, 0, 0)
local x, y, z, R00, R01, R02, R10, R11, R12, R20, R21, R22 = cf:GetComponents()

print(cf.LookVector)     --> (-0, -0, -1)
print(-cf.ZVector)       --> (-0, -0, -1)
print(-R02, -R12, -R22)  --> (-0 -0 -1)
```

Adding a [CFrame](CFrame.md) object's
[LookVector](CFrame.md) to itself produces a
[CFrame](CFrame.md) moved forward in whichever direction it's facing by 1
unit.


**Type:** Vector3

### CFrame.RightVector

The right-direction component of the [CFrame](CFrame.md) object's
orientation.


The right-direction component of the [CFrame](CFrame.md) object's
orientation. Equivalent to [XVector](CFrame.md) or the first
column of the rotation matrix.

```lua
local cf = CFrame.new(0, 0, 0)
local x, y, z, R00, R01, R02, R10, R11, R12, R20, R21, R22 = cf:GetComponents()

print(cf.RightVector)  --> (1, 0, 0)
print(cf.XVector)      --> (1, 0, 0)
print(R00, R10, R20)   --> (1 0 0)
```


**Type:** Vector3

### CFrame.UpVector

The up-direction component of the [CFrame](CFrame.md) object's orientation.


The up-direction component of the [CFrame](CFrame.md) object's orientation.
Equivalent to [YVector](CFrame.md) or the second column of
the rotation matrix.

```lua
local cf = CFrame.new(0, 0, 0)
local x, y, z, R00, R01, R02, R10, R11, R12, R20, R21, R22 = cf:GetComponents()

print(cf.UpVector)    --> (0, 1, 0)
print(cf.YVector)     --> (0, 1, 0)
print(R01, R11, R21)  --> (0 1 0)
```


**Type:** Vector3

### CFrame.XVector

Equivalent to [RightVector](CFrame.md).


The X component of the [CFrame](CFrame.md) object's orientation. Equivalent
to [RightVector](CFrame.md) or the first column of the
rotation matrix.

```lua
local cf = CFrame.new(0, 0, 0)
local x, y, z, R00, R01, R02, R10, R11, R12, R20, R21, R22 = cf:GetComponents()

print(cf.XVector)      --> (1, 0, 0)
print(cf.RightVector)  --> (1, 0, 0)
print(R00, R10, R20)   --> (1 0 0)
```


**Type:** Vector3

### CFrame.YVector

Equivalent to [UpVector](CFrame.md).


The Y component of the [CFrame](CFrame.md) object's orientation. Equivalent
to [UpVector](CFrame.md) or the second column of the
rotation matrix.

```lua
local cf = CFrame.new(0, 0, 0)
local x, y, z, R00, R01, R02, R10, R11, R12, R20, R21, R22 = cf:GetComponents()

print(cf.YVector)     --> (0, 1, 0)
print(cf.UpVector)    --> (0, 1, 0)
print(R01, R11, R21)  --> (0 1 0)
```


**Type:** Vector3

### CFrame.ZVector

The Z component of the [CFrame](CFrame.md) object's orientation. Equivalent
to the third column of the rotation matrix.


The Z component of the [CFrame](CFrame.md) object's orientation. Equivalent
to the negated [LookVector](CFrame.md) or the third column
of the rotation matrix.

```lua
local cf = CFrame.new(0, 0, 0)
local x, y, z, R00, R01, R02, R10, R11, R12, R20, R21, R22 = cf:GetComponents()

print(cf.ZVector)      --> (0, 0, 1)
print(-cf.LookVector)  --> (0, 0, 1)
print(R02, R12, R22)   --> (0 0 1)
```


**Type:** Vector3

## Methods

### CFrame:Inverse

Returns the inverse of the [CFrame](CFrame.md).


Returns the inverse of the [CFrame](CFrame.md), representing the
transformation that undoes the original. For any [CFrame](CFrame.md) `cf`,
the expression `cf * cf:Inverse()` produces the identity
[CFrame](CFrame.md). The inverse reverses both the rotation (transposing the
rotation matrix) and the translation.


**Returns**

- result (`CFrame`): The inverse CFrame that reverses this transformation.


### CFrame:Lerp

Returns a [CFrame](CFrame.md) interpolated between itself and `goal` by the
fraction `alpha`.


Returns a [CFrame](CFrame.md) interpolated between itself and `goal` by the
fraction `alpha`. The positional component is interpolated linearly while
the rotational component is interpolated using spherical linear
interpolation (slerp), producing a constant-speed rotation along the
shortest arc. An `alpha` of 0 returns the original [CFrame](CFrame.md) and
an `alpha` of 1 returns `goal`.


**Parameters**

- goal (`CFrame`): The target CFrame to interpolate toward.


- alpha (`number`): The interpolation fraction, where 0 is the original and 1 is `goal`.


**Returns**

- result (`CFrame`): The interpolated CFrame between the original and `goal`.


### CFrame:Orthonormalize

Returns an orthonormalized copy of the [CFrame](CFrame.md).


Returns an orthonormalized copy of the [CFrame](CFrame.md). The
[BasePart.CFrame](../classes/BasePart.md) property automatically applies orthonormalization,
but other APIs which take [CFrames](CFrame.md) do not, so this method
is occasionally necessary when incrementally updating a [CFrame](CFrame.md)
and using it with them.


**Returns**

- result (`CFrame`): A copy of this CFrame with its rotation matrix orthonormalized.


### CFrame:ToWorldSpace

Receives one or more [CFrame](CFrame.md) objects and returns them
transformed from object to world space.


Receives one or more [CFrame](CFrame.md) objects and returns them
transformed from object to world space. Equivalent to:

`CFrame * cf`

```lua
local cf = CFrame.new(5, 10, 0)

local offset = CFrame.new(0, 2, 0)

-- Output world space of offset CFrame relative to calling CFrame
print(cf:ToWorldSpace(offset))  --> 5, 12, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1
```


**Parameters**

- ... (`Tuple<CFrame>`): One or more CFrames specified in object (local) space.


**Returns**

- result (`Tuple<CFrame>`): The CFrames transformed into world space.


### CFrame:ToObjectSpace

Receives one or more [CFrame](CFrame.md) objects and returns them
transformed from world to object space.


Receives one or more [CFrame](CFrame.md) objects and returns them
transformed from world to object space. Equivalent to:

`CFrame:Inverse() * cf`


**Parameters**

- ... (`Tuple<CFrame>`): One or more CFrames specified in world space.


**Returns**

- result (`Tuple<CFrame>`): The CFrames transformed into object (local) space.


### CFrame:PointToWorldSpace

Receives one or more [Vector3](Vector3.md) objects and returns them
transformed from object to world space.


Receives one or more [Vector3](Vector3.md) objects and returns them
transformed from object to world space. Equivalent to:

`CFrame * v3`

```lua
local cf = CFrame.new(5, 10, 0)

-- Output core world space of the CFrame
print(cf:PointToWorldSpace())  --> 5, 10, 0
-- Output world space of a Vector3 (0, 4, 0) relative to the CFrame (object space)
print(cf:PointToWorldSpace(Vector3.new(0, 4, 0)))  --> 5, 14, 0
```


**Parameters**

- ... (`Tuple<Vector3>`): One or more points specified in object (local) space.


**Returns**

- result (`Tuple<Vector3>`): The points transformed into world space.


### CFrame:PointToObjectSpace

Receives one or more [Vector3](Vector3.md) objects and returns them
transformed from world to object space.


Receives one or more [Vector3](Vector3.md) objects and returns them
transformed from world to object space. Equivalent to:

`CFrame:Inverse() * v3`


**Parameters**

- ... (`Tuple<Vector3>`): One or more points specified in world space.


**Returns**

- result (`Tuple<Vector3>`): The points transformed into object (local) space.


### CFrame:VectorToWorldSpace

Receives one or more [Vector3](Vector3.md) objects and returns them rotated
from object to world space.


Receives one or more [Vector3](Vector3.md) objects and returns them rotated
from object to world space. Equivalent to:

`(CFrame - CFrame.Position) * v3`


**Parameters**

- ... (`Tuple<Vector3>`): One or more direction vectors specified in object (local) space.


**Returns**

- result (`Tuple<Vector3>`): The vectors rotated into world space (translation ignored).


### CFrame:VectorToObjectSpace

Receives one or more [Vector3](Vector3.md) objects and returns them rotated
from world to object space.


Receives one or more [Vector3](Vector3.md) objects and returns them rotated
from world to object space. Equivalent to:

`(CFrame:Inverse() - CFrame:Inverse().Position) * v3`


**Parameters**

- ... (`Tuple<Vector3>`): One or more direction vectors specified in world space.


**Returns**

- result (`Tuple<Vector3>`): The vectors rotated into object (local) space (translation ignored).


### CFrame:GetComponents

Returns the values `x`, `y`, `z`, `R00`, `R01`, `R02`, `R10`, `R11`,
`R12`, `R20`, `R21`, and `R22`, where `x` `y` `z` represent the position
of the [CFrame](CFrame.md) and `R00`‑`R22` represent its 3&times;3 rotation
matrix.


Returns the 12 numeric components of the [CFrame](CFrame.md) as a tuple:
`x`, `y`, `z` (position), followed by `R00`, `R01`, `R02`, `R10`, `R11`,
`R12`, `R20`, `R21`, `R22` (the 3&times;3 rotation matrix in row-major
order). This is the reverse of the 12-argument [CFrame.new()](CFrame.md)
constructor.

```lua
local cf = CFrame.new(1, 2, 3) * CFrame.fromEulerAnglesXYZ(0, math.rad(90), 0)
local x, y, z, R00, R01, R02, R10, R11, R12, R20, R21, R22 = cf:GetComponents()
```


**Returns**

- result (`Tuple`): The 12 numeric values: x, y, z, R00, R01, R02, R10, R11, R12, R20,
R21, R22.


### CFrame:ToEulerAngles

Returns approximate angles that could be used to generate the
[CFrame](CFrame.md) using the optional [RotationOrder](../enums/RotationOrder.md).


Returns approximate angles that could be used to generate the
[CFrame](CFrame.md) using the optional [RotationOrder](../enums/RotationOrder.md). If you don't
provide `order`, the method uses [RotationOrder.XYZ](../enums/RotationOrder.md).


**Parameters**

- order (`RotationOrder`): The rotation order used for decomposition.


**Returns**

- result (`number`): The X-axis rotation angle in radians.


- result (`number`): The Y-axis rotation angle in radians.


- result (`number`): The Z-axis rotation angle in radians.


### CFrame:ToEulerAnglesXYZ

Returns the approximate angles (in radians) that could be used to generate
the [CFrame](CFrame.md) using [RotationOrder.XYZ](../enums/RotationOrder.md).


Returns the approximate angles, in radians, that could be used to generate
the [CFrame](CFrame.md) using [RotationOrder.XYZ](../enums/RotationOrder.md). The three returned
values represent rotations around the X, Y, and Z axes respectively. Due
to the nature of Euler angle decomposition, the angles are approximate and
subject to gimbal lock near pitch angles of &plusmn;90 degrees.


**Returns**

- result (`number`): The X-axis rotation angle in radians.


- result (`number`): The Y-axis rotation angle in radians.


- result (`number`): The Z-axis rotation angle in radians.


### CFrame:ToEulerAnglesYXZ

Returns the approximate angles (in radians) that could be used to generate
the [CFrame](CFrame.md) using [RotationOrder.YXZ](../enums/RotationOrder.md).


Returns the approximate angles, in radians, that could be used to generate
the [CFrame](CFrame.md) using [RotationOrder.YXZ](../enums/RotationOrder.md). The three returned
values represent rotations around the X, Y, and Z axes respectively. Due
to the nature of Euler angle decomposition, the angles are approximate and
subject to gimbal lock near pitch angles of &plusmn;90 degrees.


**Returns**

- result (`number`): The X-axis rotation angle in radians.


- result (`number`): The Y-axis rotation angle in radians.


- result (`number`): The Z-axis rotation angle in radians.


### CFrame:ToOrientation

Returns the approximate angles (in radians) that could be used to generate
the CFrame using the YXZ rotation order.


Returns the approximate angles, in radians, that could be used to generate
the [CFrame](CFrame.md) using [RotationOrder.YXZ](../enums/RotationOrder.md). Equivalent to
[CFrame:ToEulerAnglesYXZ()](CFrame.md).


**Returns**

- result (`number`): The X-axis rotation angle in radians.


- result (`number`): The Y-axis rotation angle in radians.


- result (`number`): The Z-axis rotation angle in radians.


### CFrame:ToAxisAngle

Returns a tuple containing a unit [Vector3](Vector3.md) axis and a rotation
angle in radians.


Returns a unit [Vector3](Vector3.md) representing the axis of rotation and a
number representing the angle of rotation in radians. A positive angle
represents counter-clockwise rotation when looking from the tip of the
axis vector toward the origin (right-hand rule). This is the inverse of
[CFrame.fromAxisAngle()](CFrame.md).


**Returns**

- result (`Vector3`): A unit vector representing the axis of rotation.


- result (`number`): The rotation angle in radians.


### CFrame:components

Equivalent to [CFrame:GetComponents()](CFrame.md).


Equivalent to [CFrame:GetComponents()](CFrame.md).


**Returns**

- result (`Tuple`): The 12 numeric values: x, y, z, R00, R01, R02, R10, R11, R12, R20,
R21, R22.


### CFrame:FuzzyEq

Returns `true` if the other [CFrame](CFrame.md) is sufficiently close to
this [CFrame](CFrame.md) in both position and rotation.


Returns `true` if the other [CFrame](CFrame.md) is sufficiently close to
this [CFrame](CFrame.md) in both position and rotation. The `epsilon` value
is used to control the tolerance for this similarity; this value is
optional and should be a small positive value if provided. The similarity
for position is component-wise while rotation uses a fast approximation of
the angle difference.


**Parameters**

- other (`CFrame`): The CFrame to compare against.


- epsilon (`number`): The tolerance for comparing position and rotation components.


**Returns**

- result (`bool`): True if the two CFrames are within `epsilon` of each other.


### CFrame:AngleBetween

Returns the angle, in radians, between the orientation of one
[CFrame](CFrame.md) and another.


Returns the angle, in radians, between the orientation of one
[CFrame](CFrame.md) and another. This function does not take the position of
either [CFrame](CFrame.md) into account and only looks at the relative
orientation.


**Parameters**

- other (`CFrame`): The CFrame whose orientation is compared against this CFrame.


**Returns**

- result (`number`): The angle in radians between the two orientations, in the range [0,
pi].


## Math Operations

### *

Produces a new [CFrame](CFrame.md) representing the composition of the two
[CFrames](CFrame.md).


Composes two [CFrame](CFrame.md) transformations, producing a new
[CFrame](CFrame.md) that applies the right operand's transform in the left
operand's local space. This is equivalent to
[CFrame:ToWorldSpace()](CFrame.md) and is the standard way to combine
translations and rotations.


**Operation:** *

**Type A:** CFrame

**Type B:** CFrame

**Return Type:** CFrame

### *

Produces a [Vector3](Vector3.md) transformed from object to world
coordinates.


Transforms a [Vector3](Vector3.md) from the [CFrame](CFrame.md) object's local
(object) space into world space, applying both rotation and translation.
Equivalent to [CFrame:PointToWorldSpace()](CFrame.md).


**Operation:** *

**Type A:** CFrame

**Type B:** Vector3

**Return Type:** Vector3

### +

Produces a [CFrame](CFrame.md) translated in world space by the
[Vector3](Vector3.md).


Produces a [CFrame](CFrame.md) with its position offset by the
[Vector3](Vector3.md) in world space. The orientation remains unchanged. Only
the translational component is affected; rotation is preserved as-is.


**Operation:** +

**Type A:** CFrame

**Type B:** Vector3

**Return Type:** CFrame

### -

Produces a [CFrame](CFrame.md) translated in world space by the negative
[Vector3](Vector3.md).


Produces a [CFrame](CFrame.md) with its position offset by the negated
[Vector3](Vector3.md) in world space. The orientation remains unchanged.
Equivalent to `CFrame + (-v)`.


**Operation:** -

**Type A:** CFrame

**Type B:** Vector3

**Return Type:** CFrame

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#cframe) — 42 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
