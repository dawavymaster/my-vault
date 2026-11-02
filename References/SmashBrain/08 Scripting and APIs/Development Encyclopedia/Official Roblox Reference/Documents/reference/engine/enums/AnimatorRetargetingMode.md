---
title: AnimatorRetargetingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnimatorRetargetingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimatorRetargetingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimatorRetargetingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimatorRetargetingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Animation Retargeting setting.


The AnimatorRetargetingMode Enum describes the setting for Animation
Retargeting. Retargeting adapts animations to various character rigs based on
their proportions.


## Items

### Default

Retargeting in default state, opt-in initially but subject to change.


**Value:** 0

### Disabled

Animation retargeting is off; animations play exactly as authored without
adapting joint transforms to the character's body proportions.


**Value:** 1

### Enabled

Animation retargeting is always active; the Animator adapts animations to
the character's body proportions regardless of the platform default.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
