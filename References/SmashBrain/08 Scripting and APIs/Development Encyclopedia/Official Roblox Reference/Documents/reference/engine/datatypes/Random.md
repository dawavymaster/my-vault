---
title: Random — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Random.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Random.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Random

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Random.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Generates pseudorandom numbers and directions.


The [Random](Random.md) data type generates pseudorandom numbers and directions.


## Constructors

### Random.new

Returns a new pseudorandom generator using an optional seed.


Returns a new [Random](Random.md) object. If you don't provide the seed
parameter, [Random](Random.md) uses a seed from an internal entropy source.

If you provide a seed, it should be within the range [-9007199254740991,
9007199254740991], and [Random](Random.md) will round it down to the nearest
integer. So seeds of 0, 0.99, and [math.random()](../libraries/math.md) all produce
identical generators. If you need to generate a seed and store it for
later retrieval, use [math.random(max)](../libraries/math.md).


**Parameters**

- seed (`number`): An optional number that initializes the pseudorandom number
generator's internal state, truncated toward zero to a whole number.
Should be within the range [-9007199254740991, 9007199254740991];
values outside this range are clamped to 0.


**Code Samples:** ["generating-random-seed"]

## Methods

### Random:NextInteger

Returns a pseudorandom integer uniformly distributed over `[min, max]`.


Returns a pseudorandom integer uniformly distributed over `[min, max]`,
inclusive of both endpoints. If `min` is greater than `max`, the two
values are swapped so the call still succeeds. Both arguments are
truncated toward zero to whole numbers before sampling.


**Parameters**

- min (`number`): The minimum integer value of the range (inclusive). Truncated toward
zero to a whole number.


- max (`number`): The maximum integer value of the range (inclusive). Truncated toward
zero to a whole number.


**Returns**

- result (`number`): 

### Random:NextNumber

Returns a pseudorandom number uniformly distributed over `[0, 1]`.


Returns a uniform pseudorandom real number in the range of 0 to 1,
inclusive.


**Returns**

- result (`number`): A pseudorandom number uniformly distributed over [0, 1].


### Random:NextNumber

Returns a pseudorandom number uniformly distributed over `[min, max]`.


Returns a uniform pseudorandom real number in the range of `min` to `max`,
inclusive.


**Parameters**

- min (`number`): The minimum value of the range (inclusive).


- max (`number`): The maximum value of the range (inclusive).


**Returns**

- result (`number`): A pseudorandom number uniformly distributed over [min, max].


### Random:Shuffle

Uniformly shuffles a table in-place.


Uniformly shuffles the array part of `tb` in-place using `NextInteger` to
pick indices. If there are any `nil` "holes" in the array part of the
table, `Shuffle` throws an error, since shuffling could change the length.

The hash part of `tb` is ignored. No metamethods of `tb` are invoked.

The shuffle is defined to be a Fisher-Yates shuffle so the number of
`NextInteger` calls is guaranteed to be consistent between engine versions
for a given size of table.


**Parameters**

- tb (`table`): The table whose array part is shuffled in-place.


**Returns**

- result (`()`): 

### Random:NextUnitVector

Returns a unit vector with a pseudorandom direction.


Returns a unit vector with a pseudorandom direction. Vectors returned from
this function are uniformly distributed over the unit sphere.


**Returns**

- result (`Vector3`): A unit vector with a pseudorandom direction.


### Random:Clone

Returns a new Random object with the same state as the original.


Returns a new [Random](Random.md) object whose internal state is copied from
the original. After cloning, both the original and the clone produce the
same sequence of pseudorandom values going forward, but they advance
independently — consuming a value from one does not affect the other.


**Returns**

- result (`Random`): A new Random object with the same internal state as the original.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#random) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
