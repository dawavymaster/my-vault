---
title: UserInputType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UserInputType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UserInputType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UserInputType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UserInputType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the type of a user input event.


The **UserInputType** enum describes the kind of input being performed (mouse,
keyboard, gamepad, touch, etc). This enum is used by the
[InputObject.UserInputType](../classes/InputObject.md) property of the same name, as well as
various [UserInputService](../classes/UserInputService.md) and [GuiObject](../classes/GuiObject.md) events.


## Items

### MouseButton1

The left mouse button.


**Value:** 0

### MouseButton2

The right mouse button.


**Value:** 1

### MouseButton3

The middle mouse button.


**Value:** 2

### MouseWheel

The mouse wheel.


**Value:** 3

### MouseMovement

Movement of the mouse. Fires changed events each time the player's cursor
position changes and when the move enters/leaves the game window.


**Value:** 4

### Touch

A tap on the screen from a mobile device.


**Value:** 7

### Keyboard

Key press on a keyboard.


**Value:** 8

### Focus

The client regaining focus of the Roblox window.


**Value:** 9

### Accelerometer

The accelerometer of a mobile device.


**Value:** 10

### Gyro

The Gyroscope of a mobile device.


**Value:** 11

### Gamepad1

Input from the 1st plugged in Gamepad.


**Value:** 12

### Gamepad2

Input from the 2nd plugged in Gamepad.


**Value:** 13

### Gamepad3

Input from the 3rd plugged in Gamepad.


**Value:** 14

### Gamepad4

Input from the 4th plugged in Gamepad.


**Value:** 15

### Gamepad5

Input from the 5th plugged in Gamepad.


**Value:** 16

### Gamepad6

Input from the 6th plugged in Gamepad.


**Value:** 17

### Gamepad7

Input from the 7th plugged in Gamepad.


**Value:** 18

### Gamepad8

Input from the 8th plugged in Gamepad.


**Value:** 19

### TextInput

Input of Text into a text-based [GuiObject](../classes/GuiObject.md). Normally this is only a
[TextBox](../classes/TextBox.md).


**Value:** 20

### InputMethod

Text input from an input method editor (IME).
[InputObjects](../classes/InputObject.md) with this type aren't currently fired.


**Value:** 21

### None

Unknown UserInputType.


**Value:** 22

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
