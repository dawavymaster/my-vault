---
title: UserInputState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UserInputState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UserInputState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UserInputState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UserInputState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This enum describes the state of an input that is currently or was recently
performed.


The `UserInputState` enum describes the state of an input that is currently or
was recently performed. It is used by the [InputObject.UserInputState](../classes/InputObject.md)
property of the same name, as well as various [UserInputService](../classes/UserInputService.md) and
[GuiObject](../classes/GuiObject.md) events.

Depending on the [UserInputType](UserInputType.md), input may follow states differently:

- Simple button and key presses generally follow a simple `Begin` to `End`
  flow. Analog gamepad trigger buttons are similar to button presses but will
  use `Change` as the trigger pressure changes.
- Mouse movement generally follows `Begin` (mouse-over) to `Change` (mouse
  movement) to `End` (mouse-leave).
- Touch input behaves somewhat similarly to mouse movement. `Begin` and `End`
  occur when the user starts or ends touching the screen, respectively. The
  same [InputObject](../classes/InputObject.md) is used for the same touch point.
- Gamepad thumbstick controls will cause `Change` to occur each frame the
  position changes.


## Items

### Begin

Occurs when an [InputObject](../classes/InputObject.md) starts to interact with the experience.
For example, a mouse button down, a key down, or when the player begins
touching the screen.


**Value:** 0

### Change

Occurs each frame an [InputObject](../classes/InputObject.md) has already begun interacting
with the experience and part of its state is changing. For example,
movement of the mouse position, a gamepad thumbstick movement, an analog
gamepad trigger button change, or screen touch point change.


**Value:** 1

### End

Occurs when an [InputObject](../classes/InputObject.md) finishes interacting with the
experience. For example, a mouse button up, a key up, or when the player
stops touching the screen.


**Value:** 2

### Cancel

A special circumstance state that indicates this input is no longer
relevant, particularly with [ContextActionService](../classes/ContextActionService.md). For example,
binding two action-handling functions will cause the first to `Cancel` if
an input was already in-progress when the second was bound.


**Value:** 3

### None

A state that should never be seen in an experience; essentially just marks
the end of the enum.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
