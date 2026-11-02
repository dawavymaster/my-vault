---
title: ProximityPromptInputType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ProximityPromptInputType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProximityPromptInputType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ProximityPromptInputType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ProximityPromptInputType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the input method a player is using when a [ProximityPrompt](../classes/ProximityPrompt.md)
is shown.


[ProximityPromptInputType](ProximityPromptInputType.md) is passed to
[ProximityPrompt.PromptShown](../classes/ProximityPrompt.md) and
[ProximityPromptService.PromptShown](../classes/ProximityPromptService.md) to indicate which input device the
player is using. [ProximityPromptService](../classes/ProximityPromptService.md) switches shown prompts when
the active input type changes so button hints match the device (keyboard,
gamepad, or touch).


## Items

### Keyboard

The player is using keyboard and mouse input.


**Value:** 0

### Gamepad

The player is using a gamepad controller.


**Value:** 1

### Touch

The player is using a touch screen.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
