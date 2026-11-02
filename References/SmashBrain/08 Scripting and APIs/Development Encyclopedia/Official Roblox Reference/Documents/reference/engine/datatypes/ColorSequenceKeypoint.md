---
title: ColorSequenceKeypoint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/ColorSequenceKeypoint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ColorSequenceKeypoint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A color and time value that represents a keypoint in a
[ColorSequence](ColorSequence.md).


The [ColorSequenceKeypoint](ColorSequenceKeypoint.md) data type represents a single keypoint in
a [ColorSequence](ColorSequence.md). Each keypoint has a time position between `0` and
`1` and a [Color3](Color3.md) value that defines the color at that point in the
sequence. Properties that use a [ColorSequence](ColorSequence.md), such as
[ParticleEmitter.Color](../classes/ParticleEmitter.md), [Beam.Color](../classes/Beam.md), and [Trail.Color](../classes/Trail.md),
interpolate linearly between consecutive keypoints in RGB color space.

```lua
local keypoints = {
    ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 0, 0)),
    ColorSequenceKeypoint.new(0.5, Color3.fromRGB(0, 255, 0)),
    ColorSequenceKeypoint.new(1, Color3.fromRGB(0, 0, 255)),
}
local colorSequence = ColorSequence.new(keypoints)
```


## Constructors

### ColorSequenceKeypoint.new

Returns a ColorSequenceKeypoint from the given time and color.


Returns a [ColorSequenceKeypoint](ColorSequenceKeypoint.md) with the given `time` and
`color`. The `time` parameter should be a number between 0 and 1, where 0
represents the beginning of the sequence and 1 represents the end. The
`color` parameter is a [Color3](Color3.md) whose components must each be
between 0 and 1.


**Parameters**

- time (`number`): The position of the keypoint along the sequence, a number between 0
and 1.


- color (`Color3`): The color value at this keypoint.


## Properties

### ColorSequenceKeypoint.Time

The relative time at which the keypoint is located.


The relative time at which this keypoint is positioned within the parent
[ColorSequence](ColorSequence.md), expressed as a number from 0 to 1 where 0 is the
beginning of the sequence and 1 is the end. Within a
[ColorSequence](ColorSequence.md), the first keypoint must have a time of 0 and the
last keypoint must have a time of 1; any intermediate keypoints must be in
ascending time order. The engine linearly interpolates colors between
consecutive keypoints in RGB color space based on their time positions.
Defaults to 0.


**Type:** number

### ColorSequenceKeypoint.Value

The Color3 value of the keypoint.


The [Color3](Color3.md) color value at this keypoint's position in the
sequence. When the engine evaluates a [ColorSequence](ColorSequence.md), it
linearly interpolates between adjacent keypoints' color values in RGB
color space based on time. Each component of the color (red, green, blue)
must be between 0 and 1. Defaults to (0, 0, 0) (black).


**Type:** Color3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#colorsequencekeypoint) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
