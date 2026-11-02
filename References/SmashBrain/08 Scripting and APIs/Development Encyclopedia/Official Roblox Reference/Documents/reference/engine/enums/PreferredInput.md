---
title: PreferredInput — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PreferredInput.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PreferredInput.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PreferredInput

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PreferredInput.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This enum is used with [UserInputService.PreferredInput](../classes/UserInputService.md) to indicate the
primary input type a player is likely using.


This enum is used with [UserInputService.PreferredInput](../classes/UserInputService.md) to indicate the
primary input type a player is likely using.


## Items

### KeyboardAndMouse

The player has connected or most recently interacted with a keyboard or
mouse.


**Value:** 0

### Gamepad

The player has connected or most recently interacted with a gamepad.


**Value:** 1

### Touch

The player's device has touch capability and no other input method is
available or was recently interacted with.


**Value:** 2

### MicroGamepad

The player has connected or most recently interacted with a gamepad
without a thumbstick (for example, a TV remote or another limited-input
gamepad), and no standard gamepad is currently connected.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
