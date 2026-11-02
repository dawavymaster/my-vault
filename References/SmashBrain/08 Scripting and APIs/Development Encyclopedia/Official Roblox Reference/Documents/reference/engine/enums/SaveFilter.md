---
title: SaveFilter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SaveFilter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SaveFilter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SaveFilter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SaveFilter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used by [DataModel.SavePlace](../classes/DataModel.md) to determine the type of save operation
This enum determines which aspects of the current place are saved, based on
the following options.


**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated enum is used by `Class.DataModel.SavePlace` which has also
been deprecated. Neither should be used in new work.


## Items

### SaveWorld

Saves only the world-related data.


**Value:** 0

### SaveGame

Saves only the game-related data.


**Value:** 1

### SaveAll

Saves all data, including both world and game-related information.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
