---
title: ActivePayerStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ActivePayerStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActivePayerStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ActivePayerStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ActivePayerStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes a player's payer status bucket for the current experience.


The `ActivePayerStatus` enum describes a player's payer status bucket for the
current experience.


## Items

### Unknown

Segment data is unavailable.


**Value:** 0

### Never

The player has not made a qualifying purchase in the experience.


**Value:** 1

### Lapsed

The player has previously spent in the experience but is not currently an
active payer.


**Value:** 2

### Casual50Percent

The player is in the casual payer bucket for the experience.


**Value:** 3

### Intermediate35Percent

The player is in the intermediate payer bucket for the experience.


**Value:** 4

### Top15Percent

The player is in the top payer bucket for the experience.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
