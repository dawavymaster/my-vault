---
title: ProximityPromptStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ProximityPromptStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProximityPromptStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ProximityPromptStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProximityPromptStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the visual style of a [ProximityPrompt](../classes/ProximityPrompt.md).


Specifies the visual style used by a [ProximityPrompt](../classes/ProximityPrompt.md). The default
value is [ProximityPromptStyle.Default](ProximityPromptStyle.md), which renders the built-in
Roblox CoreScript UI. Set [ProximityPrompt.Style](../classes/ProximityPrompt.md) to
[ProximityPromptStyle.Custom](ProximityPromptStyle.md) to suppress the built-in UI and take full
control of prompt rendering by listening to
[ProximityPromptService.PromptShown](../classes/ProximityPromptService.md) and
[ProximityPromptService.PromptHidden](../classes/ProximityPromptService.md).


**Code Samples:** ["generating-a-custom-proximity-prompt"]

## Items

### Default

Built-in Roblox CoreScript prompt UI.


**Value:** 0

### Custom

Suppresses the built-in prompt UI so you can render a custom prompt (see
[ProximityPrompt.Style](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md%29).


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
