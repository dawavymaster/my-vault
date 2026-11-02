---
title: DragDetectorResponseStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DragDetectorResponseStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DragDetectorResponseStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DragDetectorResponseStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DragDetectorResponseStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes how the clicked object will be treated once the desired motion has
been calculated.


Describes how the clicked object will be treated once the desired motion has
been calculated.


## Items

### Geometric

For an [Anchored](../classes/BasePart.md) object both inside the running
experience and in Studio edit mode, the position/orientation of the object
will be updated to exactly reflect the proposed motion. For an unanchored
object, behavior is the same as for an anchored object; however, in a
running experience, the object will be anchored at the start of the drag
and restored to unanchored upon drag release.


**Value:** 0

### Physical

An [Anchored](../classes/BasePart.md) object will default to **Geometric**
behavior as it is not affected by forces. An unanchored object will be
moved by constraint forces that attempt to bring it to the desired
position and/or orientation given by the proposed motion.


**Value:** 1

### Custom

The object will not move at all, but
[DragFrame](../classes/DragDetector.md) will still be updated and you can
respond to drag manipulation however you'd like.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
