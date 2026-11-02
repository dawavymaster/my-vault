---
title: CameraMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CameraMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CameraMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CameraMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to set [Player.CameraMode](../classes/Player.md) to determine when first person and third
person cameras should be used.


The **CameraMode** enum is used to set [Player.CameraMode](../classes/Player.md) to determine
when first person and third person cameras should be used.

#### Third Person

In the default third person mode ([Classic](https://create.roblox.com/docs/reference/engine/enums/CameraMode.md%29), the character
can be seen in the camera. While in this mode, the default behavior is:

- Players can right-click and drag (mouse), tap and drag (mobile), use the
  secondary thumbstick (gamepad), or press the left/right arrows (keyboard) to
  rotate the camera around their character.
- When a player moves their character, it faces in the corresponding movement
  direction.
- Players can zoom in and out freely, even to first person on full zoom in.

#### First Person

In first person mode ([LockFirstPerson](https://create.roblox.com/docs/reference/engine/enums/CameraMode.md%29), the player's camera
is zoomed all the way in. Unless there is a visible GUI present with the
[GuiButton.Modal](../classes/GuiButton.md) property set to `true`, moving the mouse, tap-dragging
on mobile, or using the secondary thumbstick on a gamepad will rotate the
camera around the character.


## Items

### Classic

Third person camera which can be zoomed into first person.


**Value:** 0

### LockFirstPerson

Exclusively first person camera.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
