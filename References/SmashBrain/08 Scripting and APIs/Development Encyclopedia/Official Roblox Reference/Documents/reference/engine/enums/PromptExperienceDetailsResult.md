---
title: PromptExperienceDetailsResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PromptExperienceDetailsResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptExperienceDetailsResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PromptExperienceDetailsResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptExperienceDetailsResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates how the player dismissed the experience details prompt shown by
[TeleportService:PromptExperienceDetailsAsync()](../classes/TeleportService.md).


Indicates how the player dismissed the experience details prompt displayed by
[TeleportService:PromptExperienceDetailsAsync()](../classes/TeleportService.md). The returned value
lets scripts distinguish between a player who closed the prompt without acting
and a player who initiated a teleport to the advertised experience.


## Items

### PromptClosed

The player dismissed the experience details prompt without choosing to
teleport (value `0`).


**Value:** 0

### TeleportAttempted

The player clicked the **Join** button in the experience details prompt,
initiating a teleport to the advertised experience (value `1`).


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
