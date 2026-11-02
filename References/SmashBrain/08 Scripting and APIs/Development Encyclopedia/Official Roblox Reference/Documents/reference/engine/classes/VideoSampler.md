---
title: VideoSampler — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VideoSampler.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoSampler.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoSampler

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoSampler.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object for sampling frames from video content.


This object lets you get image frames from selected timestamps of a video. To
create a [VideoSampler](VideoSampler.md), call
[VideoService:CreateVideoSamplerAsync()](VideoService.md).


**Inherits:** [Object](Object.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### VideoSampler.TimeLength

The length of the [VideoContent](VideoSampler.md) in
seconds.


The length of the [VideoContent](VideoSampler.md) in
seconds.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

### VideoSampler.VideoContent

The asset loaded into the [VideoSampler](VideoSampler.md).


The asset loaded into the [VideoSampler](VideoSampler.md).


**Type:** Content

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### VideoSampler:GetSamplesAtTimesAsync

Gets image frames at the specified timestamps.


This method allows you to get a set of image frames from a video at
specified timestamps as image [Content](../datatypes/Content.md) objects.


**Parameters**

- times (`Array`): An array of requested timestamps in seconds for which to retrieve
image frames. Each timestamp should be a number between `0` and
[TimeLength](VideoSampler.md).


**Returns**

- result (`List<VideoSample>`): An array of dictionary or nil values for each requested timestamp. If
a requested timestamp is out of range or the [VideoSampler](VideoSampler.md) was
unable to produce a sample, the corresponding entry in the returned
array will be nil.

Each dictionary contains the following keys:

- `Time` (number): The timestamp of the returned image frame in
  seconds. This value may differ slightly from the requested
  timestamp.
- `Image` ([Content](https://create.roblox.com/docs/reference/engine/datatypes/Content.md%29): A [Content](../datatypes/Content.md) with a
  [SourceType](../datatypes/Content.md) of
  [ContentSourceType.Opaque](../enums/ContentSourceType.md) containing the image frame at the
  corresponding timestamp.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#videosampler) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
