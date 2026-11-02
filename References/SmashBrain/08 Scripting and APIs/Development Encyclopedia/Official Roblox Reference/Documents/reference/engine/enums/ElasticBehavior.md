---
title: ElasticBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ElasticBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ElasticBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ElasticBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ElasticBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This enum is used by [ScrollingFrame.ElasticBehavior](../classes/ScrollingFrame.md) to control when
elastic scrolling is active on touch‑enabled devices.


This enum is used by [ScrollingFrame.ElasticBehavior](../classes/ScrollingFrame.md) to control when
elastic scrolling is active on touch‑enabled devices.


## Items

### WhenScrollable

Scrolling is elastic when there is content to be scrolled to.


**Value:** 0

### Always

Scrolling is always elastic, even when there isn't content available to
scroll to.


**Value:** 1

### Never

Scrolling is never elastic and the canvas will never scroll beyond its
bounds.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
