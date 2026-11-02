---
title: NumberSequence — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/NumberSequence.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequence.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NumberSequence

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequence.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A series of floats across a period of time.


The [NumberSequence](NumberSequence.md) data type represents a series of number values
from `0` to `1`. The number values are expressed using the
[NumberSequenceKeypoint](NumberSequenceKeypoint.md) type. This type is used in properties such
as [ParticleEmitter.Size](../classes/ParticleEmitter.md) and [Beam.Transparency](../classes/Beam.md) to define a
numerical change over time.

#### Equality

Two [NumberSequence](NumberSequence.md) objects are equivalent only if the values of
their [NumberSequenceKeypoint](NumberSequenceKeypoint.md) are equivalent, even if both would
result in similar graphs.

#### Evaluation

The [NumberSequence](NumberSequence.md) type does not have a built-in method for getting
the value at a certain time/point because keypoints can have random envelopes.
However, assuming the envelope values of your keypoints are all `0`, you can
use the following function to evaluate at a specific time.

```lua
local function evalNumberSequence(sequence: NumberSequence, time: number)
    -- If time is 0 or 1, return the first or last value respectively
    if time == 0 then
        return sequence.Keypoints[1].Value
    elseif time == 1 then
        return sequence.Keypoints[#sequence.Keypoints].Value
    end

    -- Otherwise, step through each sequential pair of keypoints
    for i = 1, #sequence.Keypoints - 1 do
        local currKeypoint = sequence.Keypoints[i]
        local nextKeypoint = sequence.Keypoints[i + 1]
        if time >= currKeypoint.Time and time < nextKeypoint.Time then
            -- Calculate how far alpha lies between the points
            local alpha = (time - currKeypoint.Time) / (nextKeypoint.Time - currKeypoint.Time)
            -- Return the value between the points using alpha
            return currKeypoint.Value + (nextKeypoint.Value - currKeypoint.Value) * alpha
        end
    end
end

local numberSequence = NumberSequence.new{
    NumberSequenceKeypoint.new(0, 0),
    NumberSequenceKeypoint.new(0.5, 1),
    NumberSequenceKeypoint.new(1, 0),
}

print(evalNumberSequence(numberSequence, 0.65))  --> 0.7
```


## Constructors

### NumberSequence.new

Returns a [NumberSequence](NumberSequence.md) with the start and end values set to
the provided `n`.


Returns a [NumberSequence](NumberSequence.md) with the start and end values set to
the provided `n`.

```lua
local numberSequence = NumberSequence.new(n)
-- Equivalent to
local numberSequence = NumberSequence.new{
    NumberSequenceKeypoint.new(0, n),
    NumberSequenceKeypoint.new(1, n)
}
```


**Parameters**

- n (`number`): The constant value used for both the start and end keypoints of the
sequence.


### NumberSequence.new

Returns a [NumberSequence](NumberSequence.md) of two keypoints with `n0` as the
start value and `n1` as the end value.


Returns a [NumberSequence](NumberSequence.md) of two keypoints with `n0` as the
start value and `n1` as the end value.

```lua
local numberSequence = NumberSequence.new(n0, n1)
-- Equivalent to
local numberSequence = NumberSequence.new{
    NumberSequenceKeypoint.new(0, n0),
    NumberSequenceKeypoint.new(1, n1)
}
```


**Parameters**

- n0 (`number`): The value at the start of the sequence (time 0).


- n1 (`number`): The value at the end of the sequence (time 1).


### NumberSequence.new

Returns a [NumberSequence](NumberSequence.md) from an array of
[NumberSequenceKeypoints](NumberSequenceKeypoint.md).


Returns a [NumberSequence](NumberSequence.md) from an array of
[NumberSequenceKeypoints](NumberSequenceKeypoint.md). The keypoints
must be provided in a non-descending time value order. At least two
keypoints must be provided, and they must have a time value of `0` (first)
and `1` (last).

```lua
local numberSequence = NumberSequence.new{
    NumberSequenceKeypoint.new(0, 0),
    NumberSequenceKeypoint.new(0.5, 0.5, 0.25),
    NumberSequenceKeypoint.new(1, 1)
}
```


**Parameters**

- Keypoints (`Array`): An array of [NumberSequenceKeypoints](NumberSequenceKeypoint.md)
ordered by non-descending time, starting at time 0 and ending at time
1, with a maximum of 20 keypoints.


## Properties

### NumberSequence.Keypoints

An array of [NumberSequenceKeypoint](NumberSequenceKeypoint.md) values in ascending order.


An array containing [NumberSequenceKeypoint](NumberSequenceKeypoint.md) values for the
[NumberSequence](NumberSequence.md).


**Type:** Array

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#numbersequence) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
