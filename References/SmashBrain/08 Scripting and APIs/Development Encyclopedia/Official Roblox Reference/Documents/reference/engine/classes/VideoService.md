---
title: VideoService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VideoService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An internal service that offers no functionality to developers.


[VideoService](VideoService.md) creates [VideoSampler](VideoSampler.md) objects used to extract
still frames from video content.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### VideoService:CreateVideoSamplerAsync

Creates a [VideoSampler](VideoSampler.md) that samples frames from the provided video
content.


Creates a [VideoSampler](VideoSampler.md) that samples frames from the provided video
content.


**Parameters**

- content (`Content`): The video content to sample from.


- options (`Dictionary?`): Options table for creating the [VideoSampler](VideoSampler.md):

- `Size` – A [VideoSampleSize](../enums/VideoSampleSize.md) value that determines the
  resolution of textures produced by the [VideoSampler](VideoSampler.md).
  Defaults to [VideoSampleSize.Small](../enums/VideoSampleSize.md). Use the smallest
  resolution that meets your needs to minimize memory usage and
  improve sampling performance.


**Returns**

- result (`VideoSampler`): The created [VideoSampler](VideoSampler.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
