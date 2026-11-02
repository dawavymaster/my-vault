---
title: SlimContentProvider — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SlimContentProvider.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SlimContentProvider.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SlimContentProvider

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SlimContentProvider.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that fetches and caches SLIM (Scalable Lightweight Interactive
Models) asset content representations for model rendering.


Not intended for use from experience scripts. [SlimContentProvider](SlimContentProvider.md)
retrieves SLIM (Scalable Lightweight Interactive Models) asset content
representations, parses them into mesh and level-of-detail metadata for the
model rendering pipeline, and signals when an asset is ready, needs a retry,
or has failed.

As a variant of [CacheableContentProvider](CacheableContentProvider.md), it caches parsed results
under a memory budget and evicts least-recently-used entries when the budget
is exceeded.


**Inherits:** [CacheableContentProvider](CacheableContentProvider.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
