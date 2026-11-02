---
title: AudioWindowSize — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AudioWindowSize.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioWindowSize.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioWindowSize

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioWindowSize.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

For audio effects that use some internal buffering, determines the window-size
used.


For audio effects that use some internal buffering, determines the window-size
used.


## Items

### Small

The smallest buffer size, providing the lowest latency at the cost of
frequency resolution.


**Value:** 0

### Medium

A mid-sized buffer that balances frequency resolution and latency.


**Value:** 1

### Large

The largest buffer size, providing higher frequency resolution at the cost
of more latency.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
