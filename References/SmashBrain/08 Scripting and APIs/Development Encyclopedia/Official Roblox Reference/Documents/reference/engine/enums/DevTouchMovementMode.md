---
title: DevTouchMovementMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DevTouchMovementMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DevTouchMovementMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DevTouchMovementMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DevTouchMovementMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Overrides the movement mode of players who are playing on touch-enabled
devices.


Overrides the movement mode of players who are playing on touch-enabled
devices.


## Items

### UserChoice

Allows players to choose their desired control scheme from the
in-experience menu. This is the default movement mode.


**Value:** 0

### Thumbstick

**Value:** 1

**Deprecation Message:** Use `DynamicThumbstick` instead.


### DPad

**Value:** 2

**Deprecation Message:** Use `DynamicThumbstick` instead.


### Thumbpad

**Value:** 3

**Deprecation Message:** Use `DynamicThumbstick` instead.


### ClickToMove

The player's character will attempt to move to a location in the world
when the player taps a location.


**Value:** 4

### Scriptable

The player's character will not respond to default controls; any character
movement must be defined in custom scripts.


**Value:** 5

### DynamicThumbstick

The player's character is controlled with a virtual thumbstick that
appears when they touch the lower portion of the screen. Jumping is
controlled with a separate button.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
