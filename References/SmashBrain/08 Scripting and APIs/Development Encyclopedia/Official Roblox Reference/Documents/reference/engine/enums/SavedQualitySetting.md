---
title: SavedQualitySetting — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SavedQualitySetting.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SavedQualitySetting.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SavedQualitySetting

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SavedQualitySetting.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents the user's saved graphics quality preference, stored in
[UserGameSettings.SavedQualityLevel](../classes/UserGameSettings.md).


Represents the user's saved graphics quality preference, stored in
[UserGameSettings.SavedQualityLevel](../classes/UserGameSettings.md). When set to
[SavedQualitySetting.Automatic](SavedQualitySetting.md), the engine selects quality automatically
based on device performance; otherwise the chosen level (1–10) is persisted
across sessions and applied as the initial quality setting on next launch.


## Items

### Automatic

Graphics quality is determined automatically based on device performance.


**Value:** 0

### QualityLevel1

Saved graphics quality level 1 — the lowest explicit quality setting.


**Value:** 1

### QualityLevel2

Saved graphics quality level 2.


**Value:** 2

### QualityLevel3

Saved graphics quality level 3.


**Value:** 3

### QualityLevel4

Saved graphics quality level 4.


**Value:** 4

### QualityLevel5

Saved graphics quality level 5.


**Value:** 5

### QualityLevel6

Saved graphics quality level 6.


**Value:** 6

### QualityLevel7

Saved graphics quality level 7.


**Value:** 7

### QualityLevel8

Saved graphics quality level 8.


**Value:** 8

### QualityLevel9

Saved graphics quality level 9.


**Value:** 9

### QualityLevel10

Saved graphics quality level 10 — the highest explicit quality setting.


**Value:** 10

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
