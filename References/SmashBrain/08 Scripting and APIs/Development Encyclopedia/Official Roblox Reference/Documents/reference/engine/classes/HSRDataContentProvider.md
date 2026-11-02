---
title: HSRDataContentProvider — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HSRDataContentProvider.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HSRDataContentProvider.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HSRDataContentProvider

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HSRDataContentProvider.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An internal service that fetches, parses, and caches hidden surface removal
(HSR) data for layered clothing; cannot be used by developers.


Internal-only; managed by the engine and cannot be used by developers.
Inherits from [CacheableContentProvider](CacheableContentProvider.md) and fetches, parses, and caches
hidden surface removal (HSR) data assets — which triangles of a layered
clothing item's mesh are occluded by overlapping garments so that geometry can
be culled when the avatar is rendered. When an HSR asset is requested, the
service downloads and decodes it into a [HiddenSurfaceRemovalAsset](HiddenSurfaceRemovalAsset.md) and
stores it in a cache.


**Inherits:** [CacheableContentProvider](CacheableContentProvider.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
