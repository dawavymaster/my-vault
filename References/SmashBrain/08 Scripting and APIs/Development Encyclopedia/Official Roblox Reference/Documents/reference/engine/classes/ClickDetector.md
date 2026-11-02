---
title: ClickDetector — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ClickDetector.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClickDetector.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ClickDetector

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClickDetector.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that provides user input on in-experience [BaseParts](BasePart.md)
and [Models](Model.md).


`ClickDetector` allows [Scripts](Script.md) and
[LocalScripts](LocalScript.md) to receive pointer input on 3D objects
through their [MouseClick](ClickDetector.md) event. They work
when parented to [BasePart](BasePart.md), [Model](Model.md), or [Folder](Folder.md) objects.
They detect basic mouse events: enter, leave, left click and right click.
Touch input on [TouchEnabled](UserInputService.md) devices also
fires click events.

The default control scripts bind [ButtonR2](../enums/KeyCode.md) to interact with
[ClickDetectors](ClickDetector.md) using
[ContextActionService:BindActivate()](ContextActionService.md), which can also be used to
override this. When using gamepads, the center dot triggers
[MouseHoverEnter](ClickDetector.md) and
[MouseHoverLeave](ClickDetector.md). The bound activation
button fires [MouseClick](ClickDetector.md).

[MaxActivationDistance](ClickDetector.md) can be used
to limit the distance a player may be from a click detector before it is no
longer clickable.

[ClickDetector](ClickDetector.md) events fire on both the client and the server. Since a
[LocalScript](LocalScript.md) will only run if it descends from a [Player](Player.md) or
player [Character](Player.md), it's usually not useful to put a
[LocalScript](LocalScript.md) inside a [ClickDetector](ClickDetector.md), since the script won't run
or the object won't be clickable. If you need a [LocalScript](LocalScript.md) to detect
[ClickDetector](ClickDetector.md) events, [StarterPlayerScripts](StarterPlayerScripts.md) may be a better
place instead.

#### Input Priority

If multiple [ClickDetectors](ClickDetector.md) may detect user input, only
the deepest will fire events. If two [ClickDetectors](ClickDetector.md) are
siblings, the first will take priority.

If an action bound with [ContextActionService](ContextActionService.md) uses the same input as a
[ClickDetector](ClickDetector.md), the action bound with [ContextActionService](ContextActionService.md) will
take priority over the click detector's events.

[UserInputService.InputBegan](UserInputService.md) will fire before [ClickDetector](ClickDetector.md)
events.


**Inherits:** [Instance](Instance.md)

**Descendants:** [DragDetector](DragDetector.md)

**Memory Category:** Instances

**Code Samples:** ["ClickDetector-Example", "Part-Anchored-Toggle"]

## Properties

### ClickDetector.CursorIcon

Sets the cursor icon to display when the mouse is hovered over the parent
of this [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md).


Sets the cursor icon to display when the mouse is hovered over the parent
of this [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md). If this property is
left blank, the detector will use the default icon.

To change the cursor icon, set this property to the asset ID of the image
you'd like to use.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### ClickDetector.CursorIconContent

Sets the cursor icon to display when the mouse is hovered over the parent
of this [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md). Only supports asset
URIs.


Sets the cursor icon to display when the mouse is hovered over the parent
of this [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md). If this property is
left blank, the detector will use the default icon.

To change the cursor icon, set this property to the asset ID of the image
you'd like to use. Only asset URIs are supported for this property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### ClickDetector.MaxActivationDistance

Maximum distance between a character and the [ClickDetector](ClickDetector.md) or
[DragDetector](DragDetector.md) for the player to be able to interact with it.


This property controls the maximum distance, in studs, between a
[Character](Player.md) and the [ClickDetector](ClickDetector.md) or
[DragDetector](DragDetector.md) for the player to be able to interact with it. For
instance, a character within 10 studs of a [ClickDetector](ClickDetector.md) or
[DragDetector](DragDetector.md) with a max activation distance of 5 would not be able
to use the detector because they are out of range.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

## Events

### ClickDetector.MouseClick

Fires when a player interacts with the parent of a [ClickDetector](ClickDetector.md)
or [DragDetector](DragDetector.md).


This event fires from either a [Script](Script.md) or [LocalScript](LocalScript.md) when
a player interacts with a [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md)
via the following inputs:

- On platforms with a mouse, when the player left mouse clicks.
- On [TouchEnabled](UserInputService.md) platforms, when
  the player taps.
- On [GamepadEnabled](UserInputService.md) platforms,
  when the center dot is over the same model and the **A** button is
  pressed and released.

Note that the player's [Character](Player.md) must be within
the [MaxActivationDistance](ClickDetector.md) of
the detector.


**Parameters**

- playerWhoClicked (`Player`): The [Player](Player.md) who clicked on the parent of a
[ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md).


**Security:** None

**Capabilities:** ["Input"]

### ClickDetector.mouseClick

**Parameters**

- playerWhoClicked (`Player`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated event is a variant of `Class.ClickDetector.MouseClick`,
which should be used instead.


**Security:** None

**Capabilities:** ["Input"]

### ClickDetector.MouseHoverEnter

Fires when the parent of a [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md)
is hovered over by a player.


This event fires from either a [Script](Script.md) or [LocalScript](LocalScript.md) when
the parent of a [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md) is hovered
over by a player. This does not entail explicit interaction with the
detector, for which you can listen to either
[MouseClick](ClickDetector.md) and
[RightMouseClick](ClickDetector.md) events.

Due to the nature of user input, you should not depend on all
[MouseHoverEnter](ClickDetector.md) events firing a
corresponding [MouseHoverLeave](ClickDetector.md) event.


**Code Samples:** ["ClickDetector-MouseHoverLeave1"]

**Parameters**

- playerWhoHovered (`Player`): The [Player](Player.md) who started hovering over the parent of a
[ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md).


**Security:** None

**Capabilities:** ["Input"]

### ClickDetector.MouseHoverLeave

Fires when a player's cursor hovers off the parent of a
[ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md).


This event fires from either a [Script](Script.md) or [LocalScript](LocalScript.md) when
a player's cursor hovers off the parent of a [ClickDetector](ClickDetector.md) or
[DragDetector](DragDetector.md). This does not entail explicit interaction with the
detector, for which you can listen to either
[MouseClick](ClickDetector.md) and
[RightMouseClick](ClickDetector.md) events.

Due to the nature of user input, you should not depend on all
[MouseHoverLeave](ClickDetector.md) events firing after
a corresponding [MouseHoverEnter](ClickDetector.md)
event.


**Code Samples:** ["ClickDetector-MouseHoverLeave1"]

**Parameters**

- playerWhoHovered (`Player`): The [Player](Player.md) whose cursor hovered off the parent of a
[ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md).


**Security:** None

**Capabilities:** ["Input"]

### ClickDetector.RightMouseClick

Fires when a player right clicks their mouse cursor on a
[ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md).


This event fires from either a [Script](Script.md) or [LocalScript](LocalScript.md) when
a player right clicks their mouse cursor on a [ClickDetector](ClickDetector.md) or
[DragDetector](DragDetector.md). Note that the player's
[Character](Player.md) must be within the
[MaxActivationDistance](ClickDetector.md) of the
detector.


**Parameters**

- playerWhoClicked (`Player`): The [Player](Player.md) who right clicked their mouse cursor on the parent
of a [ClickDetector](ClickDetector.md) or [DragDetector](DragDetector.md).


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#clickdetector) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
