---
title: AvatarSettingsBuildMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsBuildMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsBuildMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsBuildMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsBuildMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether players can freely scale their avatar body or whether the
experience enforces custom scale ranges.


Determines whether avatar body scaling in an experience uses full
platform-wide limits (player's choice) or creator-defined custom ranges. This
enum is used by the `BuildMode` property to control how avatar height, width,
head, body type, and proportions scales are constrained when a player joins
the experience.


## Items

### PlayerChoice

Players can scale their avatar body freely within the full platform-wide
limits. This is the default value.


**Value:** 0

### CustomBuild

The experience enforces creator-defined min/max ranges for avatar body
scales (height, width, head, body type, and proportions), overriding the
platform defaults.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
