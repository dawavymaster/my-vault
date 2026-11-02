---
title: AvatarSettingsAnimationClipsMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsAnimationClipsMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAnimationClipsMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsAnimationClipsMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAnimationClipsMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether avatar animation clips are defined by the experience or if
they are determined by `AnimationPacksMode`.


Determines whether custom experience-defined avatar animation clips override
the clips determined by the `AnimationPacksMode` setting. This enum is the
type of `AnimationClipsMode`, which defaults to
[AvatarSettingsAnimationClipsMode.PlayerChoice](AvatarSettingsAnimationClipsMode.md).


## Items

### PlayerChoice

The clips determined by the `AnimationPacksMode` are used, without
experience-level overrides.


**Value:** 0

**Tags:** ["Deprecated"]

### CustomClips

The experience overrides individual animation clips using the per-clip
enabled and ID properties on `AvatarAnimationRules` (for example,
`CustomRunAnimationEnabled` and `CustomRunAnimationId`). Only clips whose
enabled flag is true are replaced.


**Value:** 1

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
