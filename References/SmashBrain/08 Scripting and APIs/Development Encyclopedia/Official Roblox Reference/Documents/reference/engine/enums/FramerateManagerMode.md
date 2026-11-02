---
title: FramerateManagerMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FramerateManagerMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FramerateManagerMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FramerateManagerMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FramerateManagerMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the Frame Rate Manager (FRM) adjusts rendering quality to
maintain target frame rates.


Controls how the Frame Rate Manager (FRM) dynamically scales rendering quality
— including view distance, block count, and quality level — to meet frame rate
targets. The FRM is enabled separately via [RenderSettings.EnableFRM](../classes/RenderSettings.md);
this enum selects its operating mode when active.


## Items

### Automatic

The engine selects whether to run FRM based on hardware and platform
context. This is the default.


**Value:** 0

### On

FRM is explicitly enabled and dynamically adjusts rendering quality to
meet frame rate targets.


**Value:** 1

### Off

FRM quality throttling is disabled; block count is fixed at the baseline
level regardless of frame rate.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
