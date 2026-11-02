---
title: AvatarSettingsJumpMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsJumpMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsJumpMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsJumpMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsJumpMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether the avatar jump setting for an experience is configured
using jump height (studs) or jump power (force).


Determines whether the avatar jump setting for an experience is configured
using jump height (in studs) or jump power (as an upward force). Maps to
[Humanoid.UseJumpPower](../classes/Humanoid.md): [AvatarSettingsJumpMode.JumpHeight](AvatarSettingsJumpMode.md) sets
`UseJumpPower` to false so that [Humanoid.JumpHeight](../classes/Humanoid.md) is used, while
[AvatarSettingsJumpMode.JumpPower](AvatarSettingsJumpMode.md) sets `UseJumpPower` to true so that
[Humanoid.JumpPower](../classes/Humanoid.md) is used.


## Items

### JumpHeight

The avatar jump is configured using [Humanoid.JumpHeight](../classes/Humanoid.md), which
specifies the target jump height in studs. Corresponds to
[Humanoid.UseJumpPower](../classes/Humanoid.md) being false.


**Value:** 0

### JumpPower

The avatar jump is configured using [Humanoid.JumpPower](../classes/Humanoid.md), which
applies an upward force to the character. Corresponds to
[Humanoid.UseJumpPower](../classes/Humanoid.md) being true.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
