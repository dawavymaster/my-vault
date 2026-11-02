---
title: AvatarSettingsAppearanceMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsAppearanceMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAppearanceMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsAppearanceMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAppearanceMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines how the avatar's body-part appearance is sourced in an experience
that uses `AvatarBodyRules`.


Used by `AppearanceMode` to control whether players retain their own avatar
body parts or the experience overrides them with custom assets. Defaults to
[AvatarSettingsAppearanceMode.PlayerChoice](AvatarSettingsAppearanceMode.md).

When set to [AvatarSettingsAppearanceMode.CustomParts](AvatarSettingsAppearanceMode.md), individual body
parts (head, face, torso, arms, legs, eyebrows, eyelashes, mood) can each be
independently enabled and assigned a custom asset ID. When set to
[AvatarSettingsAppearanceMode.CustomBody](AvatarSettingsAppearanceMode.md), the entire body is replaced as
a single unit using `CustomBodyType` and `CustomBodyBundleId`.


## Items

### PlayerChoice

Players keep their own avatar body parts; the experience does not override
any body-part assets.


**Value:** 0

**Tags:** ["Deprecated"]

### CustomParts

The experience overrides individual body parts (head, face, torso, arms,
legs) using per-part asset IDs and enablement settings on
`AvatarBodyRules`.


**Value:** 1

**Tags:** ["Deprecated"]

### CustomBody

The experience replaces the avatar's entire body as a single unit, using
`CustomBodyType` and `CustomBodyBundleId`.


**Value:** 2

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
