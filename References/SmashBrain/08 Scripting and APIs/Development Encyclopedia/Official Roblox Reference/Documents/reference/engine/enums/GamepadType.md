---
title: GamepadType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/GamepadType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GamepadType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GamepadType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GamepadType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the hardware type of a connected gamepad controller.


Identifies the hardware type of a connected gamepad (for example PlayStation
or Xbox). Detected when a gamepad connects. On console platforms the value is
fixed to the platform's native controller type; elsewhere it reflects the most
recently connected gamepad, defaulting to [GamepadType.Unknown](GamepadType.md) when none
has connected or the type cannot be determined.

Use [UserInputService:GetImageForKeyCode()](../classes/UserInputService.md) to get an image
representation of a KeyCode for a given gamepad.


## Items

### Unknown

A gamepad whose hardware type could not be determined, or no gamepad has
connected yet.


**Value:** 0

### PS4

A Sony PlayStation 4 DualShock controller.


**Value:** 1

### PS5

A Sony PlayStation 5 DualSense controller.


**Value:** 2

### XboxOne

A Microsoft Xbox One controller.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
