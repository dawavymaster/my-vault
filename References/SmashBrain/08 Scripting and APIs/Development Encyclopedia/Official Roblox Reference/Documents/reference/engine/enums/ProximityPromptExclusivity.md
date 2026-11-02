---
title: ProximityPromptExclusivity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ProximityPromptExclusivity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProximityPromptExclusivity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ProximityPromptExclusivity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProximityPromptExclusivity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how a [ProximityPrompt](../classes/ProximityPrompt.md) competes with other prompts for screen
visibility.


Controls whether a [ProximityPrompt](../classes/ProximityPrompt.md) is always shown, shares a single
global display slot with all other prompts, or competes only with prompts
bound to the same input key. Set via the [ProximityPrompt.Exclusivity](../classes/ProximityPrompt.md)
property, which defaults to [ProximityPromptExclusivity.OnePerButton](ProximityPromptExclusivity.md).


## Items

### OnePerButton

One prompt will be shown per input [KeyCode](KeyCode.md).


**Value:** 0

### OneGlobally

Only one prompt will be shown with this setting.


**Value:** 1

### AlwaysShow

This prompt will always show when in range and visible.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
