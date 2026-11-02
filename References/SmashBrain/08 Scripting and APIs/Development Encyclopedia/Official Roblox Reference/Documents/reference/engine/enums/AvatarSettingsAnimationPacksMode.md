---
title: AvatarSettingsAnimationPacksMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsAnimationPacksMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAnimationPacksMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsAnimationPacksMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAnimationPacksMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines which base animation pack is applied to avatar characters,
controlling whether players use their own equipped animations or the
experience forces a standard R15 or R6 animation set.


Determines which base animation pack (locomotion assets such as run, walk,
fall, jump, idle, swim, swim idle, and climb) is applied to avatar characters.
This is the type of `AvatarAnimationRules.AnimationPacksMode`, which defaults
to [AvatarSettingsAnimationPacksMode.PlayerChoice](AvatarSettingsAnimationPacksMode.md).


## Items

### PlayerChoice

The player's own equipped animation pack is used. The character's Animate
script supplies the animations without experience-level overrides.


**Value:** 0

### StandardR15

The experience forces the standard R15 animation pack on all characters,
overriding player-equipped animations with a fixed set of R15 locomotion
clips.


**Value:** 1

### StandardR6

The experience forces the standard R6 animation pack on all (R15)
characters, overriding player-equipped animations with a fixed set of
R6-style locomotion clips plus additional R6-style emote and tool
animations.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
