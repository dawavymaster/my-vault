---
title: FacialAnimationStreamingState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FacialAnimationStreamingState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FacialAnimationStreamingState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FacialAnimationStreamingState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FacialAnimationStreamingState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A bitmask enum describing which facial animation streaming capabilities are
active for a user or service.


`FacialAnimationStreamingState` is a bitmask enum that represents which facial
animation streaming modalities are currently enabled. Values can be combined
via bitwise OR to represent multiple active states simultaneously. It covers
both per-user opt-in state and place- or server-level enablement.


## Items

### None

Indicates that no facial animation streaming is active.


**Value:** 0

### Audio

Indicates that audio-based facial animation streaming is enabled for the
user.


**Value:** 1

### Video

Indicates that video-based facial animation streaming is enabled for the
user.


**Value:** 2

### Place

Indicates that facial animation streaming is enabled at the place level.


**Value:** 4

### Server

Indicates that facial animation streaming is enabled at the server level.


**Value:** 8

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
