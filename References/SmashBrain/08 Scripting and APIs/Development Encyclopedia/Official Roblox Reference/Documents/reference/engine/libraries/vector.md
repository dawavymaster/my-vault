---
title: vector — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-library
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/libraries/vector.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# vector

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A library of vector functions.


This library implements functionality for the vector type in addition to the
built-in primitive operator support. It uses vectors with three components
(`x`, `y`, and `z`).

Individual vector components can be accessed using the fields `x` or `X`, `y`
or `Y`, `z` or `Z`. Since vector values are immutable, writing to individual
components is not supported.


## Properties

### vector.zero

Constant vector with all components set to `0`.


A pre-allocated constant equivalent to `vector.create(0, 0, 0)`. Useful as
a default value or additive identity in vector arithmetic without
allocating a new vector each time.


**Type:** vector

### vector.one

Constant vector with all components set to `1`.


A pre-allocated constant equivalent to `vector.create(1, 1, 1)`. Useful as
a multiplicative identity or scale factor in vector arithmetic without
allocating a new vector each time.


**Type:** vector

## Functions

### vector.create

Creates a new vector with the given component values.


Creates a new vector with the given component values. The `z` parameter
defaults to `0` when omitted, so `vector.create(1, 2)` is equivalent to
`vector.create(1, 2, 0)`.


**Parameters**

- x (`number`): The x component of the new vector.


- y (`number`): The y component of the new vector.


- z (`number`): The z component of the new vector. Defaults to `0` when omitted.


**Returns**

- result (`vector`): A new vector with the specified x, y, and z component values.


### vector.magnitude

Calculates the magnitude of a given vector.


Returns the magnitude (Euclidean length) of the vector, computed as
`math.sqrt(vec.x^2 + vec.y^2 + vec.z^2)`.


**Parameters**

- vec (`vector`): The vector whose magnitude is computed.


**Returns**

- result (`number`): The Euclidean length of the vector.


### vector.normalize

Computes the normalized version (unit vector) of a given vector.


Returns a unit vector (magnitude of 1) pointing in the same direction as
the input. Computed as `vec / vector.magnitude(vec)`. If the input vector
has zero magnitude, the result contains `nan` components.


**Parameters**

- vec (`vector`): The vector to normalize.


**Returns**

- result (`vector`): A unit vector pointing in the same direction as the input.


### vector.cross

Computes the cross product of two vectors.


Returns the cross product of two vectors, which is a vector perpendicular
to both inputs whose magnitude equals the area of the parallelogram they
span. The result is computed as
`vector.create(vec1.y*vec2.z - vec1.z*vec2.y, vec1.z*vec2.x - vec1.x*vec2.z, vec1.x*vec2.y - vec1.y*vec2.x)`.


**Parameters**

- vec1 (`vector`): The first operand vector.


- vec2 (`vector`): The second operand vector.


**Returns**

- result (`vector`): A vector perpendicular to both inputs whose magnitude equals the area
of the parallelogram they span.


### vector.dot

Computes the dot product of two vectors.


Returns the dot product (scalar product) of two vectors, computed as
`vec1.x*vec2.x + vec1.y*vec2.y + vec1.z*vec2.z`. The result is a single
number equal to the product of the magnitudes of the two vectors times the
cosine of the angle between them.


**Parameters**

- vec1 (`vector`): The first operand vector.


- vec2 (`vector`): The second operand vector.


**Returns**

- result (`number`): The scalar dot product of the two vectors.


### vector.angle

Computes the angle between two vectors in radians.


Computes the angle between two vectors in radians. The axis, if specified,
is used to determine the sign of the angle.


**Parameters**

- vec1 (`vector`): The first vector.


- vec2 (`vector`): The second vector.


- axis (`vector?`): An optional reference axis used to determine the sign of the returned
angle.


**Returns**

- result (`number`): The angle between the two vectors in radians, signed if an axis is
provided.


### vector.floor

Applies [math.floor()](math.md) to every component of the input vector.


Returns a new vector with each component rounded down to the nearest
integer, equivalent to
`vector.create(math.floor(vec.x), math.floor(vec.y), math.floor(vec.z))`.


**Parameters**

- vec (`vector`): The vector whose components are rounded down.


**Returns**

- result (`vector`): A new vector with each component rounded down to the nearest integer.


### vector.ceil

Applies [math.ceil()](math.md) to every component of the input vector.


Returns a new vector with each component rounded up to the nearest
integer, equivalent to
`vector.create(math.ceil(vec.x), math.ceil(vec.y), math.ceil(vec.z))`.


**Parameters**

- vec (`vector`): The vector whose components are rounded up.


**Returns**

- result (`vector`): A new vector with each component rounded up to the nearest integer.


### vector.abs

Applies [math.abs()](math.md) to every component of the input vector.


Returns a new vector with each component replaced by its absolute value,
equivalent to
`vector.create(math.abs(vec.x), math.abs(vec.y), math.abs(vec.z))`.


**Parameters**

- vec (`vector`): The vector whose components are made absolute.


**Returns**

- result (`vector`): A new vector with each component replaced by its absolute value.


### vector.sign

Applies [math.sign()](math.md) to every component of the input vector.


Returns a new vector where each component is `1` if the corresponding
input component is positive, `-1` if negative, or `0` if zero. Equivalent
to `vector.create(math.sign(vec.x), math.sign(vec.y), math.sign(vec.z))`.
The behavior for negative zero and `nan` is consistent with `math.sign`.


**Parameters**

- vec (`vector`): The vector whose component signs are extracted.


**Returns**

- result (`vector`): A new vector where each component is the sign of the corresponding
input component.


### vector.clamp

Applies [math.clamp()](math.md) to every component of the input vector.


Returns a new vector with each component clamped between the corresponding
components of `min` and `max`. Each component of `max` must be greater
than or equal to the corresponding component of `min`; otherwise, an error
is raised.


**Parameters**

- vec (`vector`): The vector whose components are clamped.


- min (`vector`): The vector of per-component minimum bounds.


- max (`vector`): The vector of per-component maximum bounds. Each component must be
greater than or equal to the corresponding component of `min`.


**Returns**

- result (`vector`): A new vector with each component clamped between the corresponding
components of `min` and `max`.


### vector.lerp

Returns a vector linearly interpolated between two vectors by a fractional
alpha.


Returns a vector linearly interpolated between two vectors (`vec1`,
`vec2`) by the fraction `alpha`. Note that `alpha` is **not** limited to
the range `[0, 1]`.


**Parameters**

- vec1 (`vector`): The starting vector (returned when `alpha` is `0`).


- vec2 (`vector`): The ending vector (returned when `alpha` is `1`).


- alpha (`number`): The interpolation fraction. Not clamped to `[0, 1]`.


**Returns**

- result (`vector`): A vector interpolated component-wise between `vec1` and `vec2`.


### vector.max

Applies [math.max()](math.md) to the corresponding components of the input
vectors.


Returns a new vector where each component is the maximum of the
corresponding components across all input vectors. Accepts a variadic
number of vectors (at least one). When a component is `nan` in one vector
but a valid number in another, the valid number is used.


**Parameters**

- ... (`vector`): One or more vectors to compare component-wise.


**Returns**

- result (`vector`): A new vector where each component is the maximum of the corresponding
components across all inputs.


### vector.min

Applies [math.min()](math.md) to the corresponding components of the input
vectors.


Returns a new vector where each component is the minimum of the
corresponding components across all input vectors. Accepts a variadic
number of vectors (at least one). When a component is `nan` in one vector
but a valid number in another, the valid number is used.


**Parameters**

- ... (`vector`): One or more vectors to compare component-wise.


**Returns**

- result (`vector`): A new vector where each component is the minimum of the corresponding
components across all inputs.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20libraries.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Libraries.md#vector) — 16 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
