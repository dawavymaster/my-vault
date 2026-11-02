---
title: NumberSequenceKeypoint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/NumberSequenceKeypoint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NumberSequenceKeypoint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents keypoint within a [NumberSequence](NumberSequence.md) with a particular time,
value, and envelope size.


The [NumberSequenceKeypoint](NumberSequenceKeypoint.md) data type represents keypoints within a
NumberSequence with a particular time, value, and envelope size.


## Constructors

### NumberSequenceKeypoint.new

Returns a keypoint with the specified time and value.


Returns a [NumberSequenceKeypoint](NumberSequenceKeypoint.md) with the given `time` and
`value`, with [Envelope](NumberSequenceKeypoint.md)
defaulting to 0 (no random variance). The `time` parameter should be a
number between 0 and 1, and `value` can be any number.


**Parameters**

- time (`number`): The relative time position of the keypoint within the sequence,
expressed as a number from 0 to 1.


- value (`number`): The base numeric value at this keypoint's time position.


### NumberSequenceKeypoint.new

Returns a keypoint with the specified time, value, and envelope.


Returns a [NumberSequenceKeypoint](NumberSequenceKeypoint.md) with the given `time`,
`value`, and `envelope`. The `envelope` parameter must be a non-negative
number that defines the amount of random variance applied to `value` at
runtime; the actual output for this keypoint is chosen randomly within
[value&nbsp;&minus;&nbsp;envelope,&nbsp;value&nbsp;+&nbsp;envelope].


**Parameters**

- time (`number`): The relative time position of the keypoint within the sequence,
expressed as a number from 0 to 1.


- value (`number`): The base numeric value at this keypoint's time position.


- envelope (`number`): The amount of random variance that can be applied to the value at
runtime; must be non-negative.


## Properties

### NumberSequenceKeypoint.Envelope

The amount of variance allowed from the value.


The amount of variance allowed from the value. For example, a value of 0.5
with an envelope of 0.1 could compute to between 0.4 and 0.6 at runtime.
The most common use case for this property is to randomize the size of
particles (within the envelope) from a
[ParticleEmitter](../classes/ParticleEmitter.md).


**Type:** number

### NumberSequenceKeypoint.Time

The relative time at which the keypoint is positioned.


The relative time at which this keypoint is positioned within the parent
[NumberSequence](NumberSequence.md), expressed as a number from 0 to 1 where 0 is
the beginning of the sequence and 1 is the end. Within a
[NumberSequence](NumberSequence.md), the first keypoint must have a time of 0 and
the last keypoint must have a time of 1; any intermediate keypoints must
be in ascending time order. The engine linearly interpolates values and
envelopes between consecutive keypoints based on their time positions.
Defaults to 0.


**Type:** number

### NumberSequenceKeypoint.Value

The base value of the keypoint.


The base numeric value at this keypoint's position in the sequence. When
the engine evaluates a [NumberSequence](NumberSequence.md), it linearly interpolates
between adjacent keypoints' values based on time. If
[Envelope](NumberSequenceKeypoint.md) is greater than 0, the
actual output at runtime may vary randomly within the range
[Value&nbsp;&minus;&nbsp;Envelope,&nbsp;Value&nbsp;+&nbsp;Envelope].
Defaults to 0.


**Type:** number

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#numbersequencekeypoint) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
