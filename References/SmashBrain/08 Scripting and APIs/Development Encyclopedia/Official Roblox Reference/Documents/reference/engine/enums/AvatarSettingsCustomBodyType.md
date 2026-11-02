---
title: AvatarSettingsCustomBodyType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsCustomBodyType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCustomBodyType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsCustomBodyType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCustomBodyType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether an experience's custom body override is identified by
individual asset references or by a single bundle ID.


This enum is used by the `CustomBodyType` property to control how a custom
avatar body is specified when `AppearanceMode` is set to `CustomBody`. The
default value is [AvatarSettingsCustomBodyType.AvatarReference](AvatarSettingsCustomBodyType.md).

When set to [AvatarSettingsCustomBodyType.AvatarReference](AvatarSettingsCustomBodyType.md), the avatar
body is assembled from per-part asset IDs configured on `AvatarBodyRules`
(head, torso, arms, legs, etc.). When set to
[AvatarSettingsCustomBodyType.BundleId](AvatarSettingsCustomBodyType.md), the entire body is sourced from
the bundle specified in `CustomBodyBundleId`.


## Items

### AvatarReference

The custom body is assembled from individual per-part asset references on
`AvatarBodyRules`. This is the default value.


**Value:** 0

**Tags:** ["Deprecated"]

### BundleId

The custom body is sourced from a single avatar bundle, identified by the
`CustomBodyBundleId` property.


**Value:** 1

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
