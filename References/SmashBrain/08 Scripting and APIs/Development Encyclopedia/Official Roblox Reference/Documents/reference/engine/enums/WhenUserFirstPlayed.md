---
title: WhenUserFirstPlayed — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WhenUserFirstPlayed.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WhenUserFirstPlayed.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WhenUserFirstPlayed

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WhenUserFirstPlayed.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes when a player first played the current experience, represented as a
bucket.


The `WhenUserFirstPlayed` enum describes when a player first played the
current experience, represented as a bucket.


## Items

### Unknown

Segment data is unavailable.


**Value:** 0

### Days0To30

The player first played the experience within the last 30 days.


**Value:** 1

### Days31To90

The player first played the experience between 31 and 90 days ago.


**Value:** 2

### Days91To180

The player first played the experience between 91 and 180 days ago.


**Value:** 3

### Days181To365

The player first played the experience between 181 and 365 days ago.


**Value:** 4

### Days366Plus

The player first played the experience more than 365 days ago.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
