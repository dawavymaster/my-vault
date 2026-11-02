---
title: StarterPack — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StarterPack.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPack.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StarterPack

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPack.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container whose contents are copied into each player's [Backpack](Backpack.md) when
their player character spawns. It is generally used to hold
[Tools](Tool.md).


`StarterPack` is a service-level container whose contents are copied into each
player's [Backpack](Backpack.md) when their player character spawns. It is generally
used to hold [Tools](Tool.md) but it can also hold
[LocalScripts](LocalScript.md) to ensure that each player gets a copy.

To ensure that certain [Tools](Tool.md) are available to specific players
instead of **all** players (`StarterPack`), use player‑specific
[StarterGear](StarterGear.md) containers or parent those [Tools](Tool.md) directly to
player [Backpacks](Backpack.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

**Code Samples:** ["Empty-StarterPack"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
