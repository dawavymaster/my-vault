---
title: Mouse — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Mouse.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Mouse.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Mouse

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Mouse.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Legacy object that contains members useful for pointer input.


**Mouse** has been superseded by [UserInputService](UserInputService.md) and
[ContextActionService](ContextActionService.md), which cover a broader scope, are more feature
rich, and support **cross-platform** patterns better. It remains supported
because of its widespread use, but you should strongly consider using these
alternatives.

The **Mouse** object houses various API for pointers, primarily for buttons
and raycasting. It can be accessed through [Player:GetMouse()](Player.md) called on
the [Players.LocalPlayer](Players.md) in a [LocalScript](LocalScript.md). It is also passed by
the [Tool.Equipped](Tool.md) event.

- It is most notable for the [Icon](Mouse.md) property, which changes
  the cursor's appearance.
- It continually raycasts the screen mouse position into the 3D world using
  the [TargetFilter](Mouse.md) property, storing the results of
  the raycast in the [Hit](Mouse.md), [Target](Mouse.md), and
  [TargetSurface](Mouse.md) properties. These can be useful
  for simple cases, but [WorldRoot:Raycast()](WorldRoot.md) should be used in more
  complicated [raycasting](../../../workspace/raycasting.md) scenarios.
- [Plugins](Plugin.md) can use [Plugin:GetMouse()](Plugin.md) to get a
  [PluginMouse](PluginMouse.md), which behaves similarly.

```lua
-- From a LocalScript:
local Players = game:GetService("Players")
local player = Players.LocalPlayer
local mouse = player:GetMouse()
-- Setting the mouse icon
mouse.Icon = "rbxasset://SystemCursors/Wait"
```

Note:

- This object does not control/restrict pointer movement. For this, see
  [UserInputService.MouseBehavior](UserInputService.md) and
  [UserInputService.MouseDeltaSensitivity](UserInputService.md).
- If two functions are connected to same input event, such as
  [Button1Down](Mouse.md), **both** functions will run when the
  event fires. There is no concept of sinking/passing input, as events don't
  support this behavior. However, [ContextActionService](ContextActionService.md) does have this
  behavior through [BindAction](ContextActionService.md).
- While a mouse may not be available on all platforms, Mouse will still
  function on mobile (touch) and console (gamepad), which don't typically have
  mice or pointer hardware. For explicit cross-platform behaviors, use
  [UserInputService](UserInputService.md) and [ContextActionService](ContextActionService.md).

  See [Input and Camera](../../../input/index.md) for more information on
  customizing inputs in your experience.


**Inherits:** [Instance](Instance.md)

**Descendants:** [PlayerMouse](PlayerMouse.md), [PluginMouse](PluginMouse.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### Mouse.Hit

The [CFrame](../datatypes/CFrame.md) of the mouse's position in 3D space.


This property indicates [CFrame](../datatypes/CFrame.md) of the mouse's position in 3D
space. Note that [Mouse.TargetFilter](Mouse.md) and its descendants will be
ignored.

Developers can get obtain the position of Hit like so:

```
local position = mouse.Hit.Position
```

Hit is often used by [Tools](Tool.md) to fire a weapon towards the mouse
in third person.

Developers looking for the [BasePart](BasePart.md) the mouse is pointing at
should use [Mouse.Target](Mouse.md).

#### How is Mouse.Hit calculated?

The position of the Hit CFrame is calculated as the point of intersection
between the mouse's internal [Ray](../datatypes/Ray.md) (an extended version of
[Mouse.UnitRay](https://create.roblox.com/docs/reference/engine/classes/Mouse.md%29) and an object in 3D space (such as a part).

The orientation of the Hit CFrame corresponds with the direction of the
[Mouse.UnitRay](Mouse.md).

```
local unitRayDirection = mouse.UnitRay.Direction
local mouseHitDirection = mouse.Hit.lookVector
-- unitRayDirection ≈ mouseHitDirection
-- the vectors are approximately equal
```

Note, the roll of the [Workspace.CurrentCamera](Workspace.md) is not used when
calculating the orientation of the Hit [CFrame](../datatypes/CFrame.md).

The mouse's internal ray extends for 1,000 studs. If the mouse is not
pointing at an object in 3D space (for example when pointing at the sky),
this property will be 1,000 studs away from the
[Workspace.CurrentCamera](Workspace.md).


**Code Samples:** ["Mouse-Hit-Laser-Beam", "mouse-origin-v-mouse-hit"]

**Type:** CFrame

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.hit

**Type:** CFrame

**Tags:** ["Hidden", "ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.Mouse.Hit` which should be
used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### Mouse.Icon

The content ID of the image used as the [Mouse](Mouse.md) icon.


**Icon** is a property that determines the image used as the pointer. If
blank, a default arrow is used. While the cursor hovers over a
[GuiButton](GuiButton.md), this property is temporarily ignored.

To hide the cursor entirely, **do not** use a transparent image &ndash;
instead, set [UserInputService.MouseIconEnabled](UserInputService.md) to false.

For getting/setting the user mouse icon in experiences, you should use
[UserInputService.MouseIcon](UserInputService.md). [Mouse.Icon](Mouse.md) will be deprecated
after the new API for plugins to set the mouse cursor is released.

##### Designing a Cursor

The following guidelines may prove useful when creating your own mouse
cursors:

- The dimensions of the image used determines the size of the cursor.
- The dimensions of the image should not exceed 256 pixels on any axis.
- The **center** of the image is where mouse inputs are issued.
- The default mouse image is 64x64 pixels, with the mouse taking up 17x24
  pixels of space.

##### System Cursors

When using a [PluginMouse](PluginMouse.md) retrieved from [Plugin:GetMouse()](Plugin.md),
you can use the following icons similar to your system's default cursors,
such as hands, arrows, I-beams, etc. You can use these with GUI events
like [MouseEnter](GuiObject.md),
[MouseLeave](GuiObject.md), and
[MouseButton1Down](GuiButton.md) to provide a
consistent Studio experience when interacting with certain kinds of GUI
components. Note that these only work for Studio plugins; they will not
work for other [Mouse](Mouse.md) objects.

<table>
    <thead>
        <tr>
            <th>Look*</th>
            <th>Asset</th>
            <th>Suggested Use</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Pointer.png)</td>
            <td><code>rbxasset://SystemCursors/Arrow</code></td>
            <td>Default clicking and selection.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-PointingHand.png)</td>
            <td><code>rbxasset://SystemCursors/PointingHand</code></td>
            <td>Hovering over an active link/button.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-OpenHand.png)</td>
            <td><code>rbxasset://SystemCursors/OpenHand</code></td>
            <td>Hovering over a draggable item.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-GrabbingHand.png)</td>
            <td><code>rbxasset://SystemCursors/ClosedHand</code></td>
            <td>Dragging an item.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-IBeam.png)</td>
            <td><code>rbxasset://SystemCursors/IBeam</code></td>
            <td>Hovering in a text field.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNS.png)</td>
            <td><code>rbxasset://SystemCursors/SizeNS</code></td>
            <td>Hovering over a vertical resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeEW.png)</td>
            <td><code>rbxasset://SystemCursors/SizeEW</code></td>
            <td>Hovering over a horizontal resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNESW.png)</td>
            <td><code>rbxasset://SystemCursors/SizeNESW</code></td>
            <td>Hovering over a corner resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNWSE.png)</td>
            <td><code>rbxasset://SystemCursors/SizeNWSE</code></td>
            <td>Hovering over a corner resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeAll.png)</td>
            <td><code>rbxasset://SystemCursors/SizeAll</code></td>
            <td>Hovering over a multi-direction resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitV.png)</td>
            <td><code>rbxasset://SystemCursors/SplitNS</code></td>
            <td>Hovering over a vertical "split" handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitH.png)</td>
            <td><code>rbxasset://SystemCursors/SplitEW</code></td>
            <td>Hovering over a horizontal "split" handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Forbidden.png)</td>
            <td><code>rbxasset://SystemCursors/Forbidden</code></td>
            <td>Hovering over a locked/forbidden item.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Wait.png)</td>
            <td><code>rbxasset://SystemCursors/Wait</code></td>
            <td>Indicating an action is in progress.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Busy.png)</td>
            <td><code>rbxasset://SystemCursors/Busy</code></td>
            <td>Indicating the system is busy.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Crosshair.png)</td>
            <td><code>rbxasset://SystemCursors/Cross</code></td>
            <td>Hovering over a pinpoint selection area.</td>
        </tr>
    </tbody>
</table>


* These appearances are approximations &mdash; the actual look is dependent on your operating system.



**Code Samples:** ["dragon-mouse-icon"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.IconContent

The content of the image used as the [Mouse](Mouse.md) icon. Only supports
asset URIs.


**Icon** is a property that determines the image used as the pointer. If
blank, a default arrow is used. While the cursor hovers over a
[GuiButton](GuiButton.md), this property is temporarily ignored. This property
only supports asset URIs.

To hide the cursor entirely, **do not** use a transparent image &ndash;
instead, set [UserInputService.MouseIconEnabled](UserInputService.md) to false.

For getting/setting the user mouse icon in experiences, you should use
[UserInputService.MouseIcon](UserInputService.md). [Mouse.Icon](Mouse.md) will be deprecated
after the new API for plugins to set the mouse cursor is released.

##### Designing a Cursor

The following guidelines may prove useful when creating your own mouse
cursors:

- The dimensions of the image used determines the size of the cursor.
- The dimensions of the image should not exceed 256 pixels on any axis.
- The **center** of the image is where mouse inputs are issued.
- The default mouse image is 64x64 pixels, with the mouse taking up 17x24
  pixels of space.

##### System Cursors

When using a [PluginMouse](PluginMouse.md) retrieved from [Plugin:GetMouse()](Plugin.md),
you can use the following icons similar to your system's default cursors,
such as hands, arrows, I-beams, etc. You can use these with GUI events
like [MouseEnter](GuiObject.md),
[MouseLeave](GuiObject.md), and
[MouseButton1Down](GuiButton.md) to provide a
consistent Studio experience when interacting with certain kinds of GUI
components. Note that these only work for Studio plugins; they will not
work for other [Mouse](Mouse.md) objects.

<table>
    <thead>
        <tr>
            <th>Look*</th>
            <th>Asset</th>
            <th>Suggested Use</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Pointer.png)</td>
            <td><code>rbxasset://SystemCursors/Arrow</code></td>
            <td>Default clicking and selection.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-PointingHand.png)</td>
            <td><code>rbxasset://SystemCursors/PointingHand</code></td>
            <td>Hovering over an active link/button.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-OpenHand.png)</td>
            <td><code>rbxasset://SystemCursors/OpenHand</code></td>
            <td>Hovering over a draggable item.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-GrabbingHand.png)</td>
            <td><code>rbxasset://SystemCursors/ClosedHand</code></td>
            <td>Dragging an item.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-IBeam.png)</td>
            <td><code>rbxasset://SystemCursors/IBeam</code></td>
            <td>Hovering in a text field.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNS.png)</td>
            <td><code>rbxasset://SystemCursors/SizeNS</code></td>
            <td>Hovering over a vertical resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeEW.png)</td>
            <td><code>rbxasset://SystemCursors/SizeEW</code></td>
            <td>Hovering over a horizontal resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNESW.png)</td>
            <td><code>rbxasset://SystemCursors/SizeNESW</code></td>
            <td>Hovering over a corner resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeNWSE.png)</td>
            <td><code>rbxasset://SystemCursors/SizeNWSE</code></td>
            <td>Hovering over a corner resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeAll.png)</td>
            <td><code>rbxasset://SystemCursors/SizeAll</code></td>
            <td>Hovering over a multi-direction resize handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitV.png)</td>
            <td><code>rbxasset://SystemCursors/SplitNS</code></td>
            <td>Hovering over a vertical "split" handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-ResizeSplitH.png)</td>
            <td><code>rbxasset://SystemCursors/SplitEW</code></td>
            <td>Hovering over a horizontal "split" handle.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Forbidden.png)</td>
            <td><code>rbxasset://SystemCursors/Forbidden</code></td>
            <td>Hovering over a locked/forbidden item.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Wait.png)</td>
            <td><code>rbxasset://SystemCursors/Wait</code></td>
            <td>Indicating an action is in progress.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Busy.png)</td>
            <td><code>rbxasset://SystemCursors/Busy</code></td>
            <td>Indicating the system is busy.</td>
        </tr>
        <tr>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Mouse-Icon-Crosshair.png)</td>
            <td><code>rbxasset://SystemCursors/Cross</code></td>
            <td>Hovering over a pinpoint selection area.</td>
        </tr>
    </tbody>
</table>


* These appearances are approximations &mdash; the actual look is dependent on your operating system.



**Code Samples:** ["dragon-mouse-icon"]

**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.Origin

A [CFrame](../datatypes/CFrame.md) positioned at the [Workspace.CurrentCamera](Workspace.md) and
oriented toward the mouse's 3D position.


The origin [Mouse](Mouse.md) property is a [CFrame](../datatypes/CFrame.md) indicating where
the mouse originated from. It is positioned at the
[Workspace.CurrentCamera](Workspace.md) and oriented toward the mouse's 3D
position.

[Mouse.UnitRay](Mouse.md) starts at the same position as Origin, and extends
for a stud in the same direction.

```lua
local unitRay = mouse.UnitRay
local origin = mouse.Origin
-- unitRay.Direction = origin.p
-- unitRay.Direction ≈ origin.lookVector
```

For the position of the [Mouse](Mouse.md) in 3D space, see [Mouse.Hit](Mouse.md).


**Code Samples:** ["mouse-origin-v-mouse-hit"]

**Type:** CFrame

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.Target

The object in 3D space the [mouse](Mouse.md) is pointing to.


The object in 3D space the [mouse](Mouse.md) is pointing to.

Note:

- If [Mouse.TargetFilter](Mouse.md) has been set, the target filter and its
  descendants will be ignored.
- When the mouse is not pointing at a [BasePart](BasePart.md), for example when
  it is pointing at the sky, Target will be `nil`.
- Developers looking for the position of the mouse in 3D space should use
  [Mouse.Hit](Mouse.md).


**Code Samples:** ["Mouse-Button1Down"]

**Type:** BasePart

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.target

**Type:** BasePart

**Tags:** ["ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.Mouse.Target` which should
be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### Mouse.TargetFilter

Determines an object (and its descendants) to be ignored when determining
[Mouse.Hit](Mouse.md) and [Mouse.Target](Mouse.md).


This property determines an object to be ignored by the mouse when
calculating [Mouse.Hit](Mouse.md) and [Mouse.Target](Mouse.md). The descendants of
the object are also ignored, so it is possible to ignore multiple objects
so long as they are a descendant of the object to which this property is
set. This property is useful when filtering models containing special
effects or decorations that should not affect [Mouse.Hit](Mouse.md) or
[Mouse.Target](Mouse.md).

This property can be set to any [Instance](Instance.md) or `nil`, for example:

```lua
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

local player = Players.LocalPlayer
local mouse = player:GetMouse()
mouse.TargetFilter = Workspace.Model
```

Note that the [Character](Player.md) of the
[Players.LocalPlayer](Players.md) is ignored by the mouse automatically.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.TargetSurface

Indicates the [NormalId](../enums/NormalId.md) of the [BasePart](BasePart.md) surface at which the
mouse is pointing.


This property indicates the [NormalId](../enums/NormalId.md) of the [BasePart](BasePart.md)
surface at which the mouse is pointing. This property is derived from the
world position of mouse ([Mouse.Hit](https://create.roblox.com/docs/reference/engine/classes/Mouse.md%29) and the part toward which the
mouse is pointing ([Mouse.Target](https://create.roblox.com/docs/reference/engine/classes/Mouse.md%29).

This property isn't meaningful when the mouse is not pointing at a part,
for example when the mouse is pointing at the sky. At the moment, this
property is set to 'Right' under these circumstances. Before using this
property, check that the mouse's target is not `nil`.


**Code Samples:** ["Mouse-TargetSurface", "Mouse-TargetSurface-2"]

**Type:** NormalId

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.UnitRay

A [Ray](../datatypes/Ray.md) directed towards the mouse's world position, originating
from the [Workspace.CurrentCamera](Workspace.md) world position.


The UnitRay property is a [Ray](../datatypes/Ray.md) directed toward the mouse's
position in 3D space (described by [Mouse.Hit](https://create.roblox.com/docs/reference/engine/classes/Mouse.md%29). It originates from
the [CFrame](Camera.md) of the [Workspace.CurrentCamera](Workspace.md).
Like all unit rays, it has a distance of 1.


**Code Samples:** ["Mouse-UnitRay"]

**Type:** Ray

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.ViewSizeX

Describes the width of the game window in pixels.


The ViewSizeX property describes the horizontal component of the game
window's size in pixels.


**Code Samples:** ["normalized-mouse-position"]

**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.ViewSizeY

Describes the height of the game window in pixels.


The ViewSizeY property describes the vertical component of the game
window's size in pixels. This length includes the space used by the
topbar.


**Code Samples:** ["normalized-mouse-position"]

**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.X

Describes the X (horizontal) component of the mouse's position on the
screen.


When detecting changes in the mouse's position on-screen, it is
recommended that you use [ContextActionService:BindAction()](ContextActionService.md) with
[UserInputType.MouseMovement](../enums/UserInputType.md) or
[UserInputService.InputChanged](UserInputService.md), which both describe the position of
the mouse using the [Position](InputObject.md) (a
[Vector3](https://create.roblox.com/docs/reference/engine/datatypes/Vector3.md%29) of an [InputObject](InputObject.md), instead of using this and
related properties.

The X property describes the horizontal component of the mouse's position
on the screen. The position is measured in pixels relative to the top left
corner, under the topbar. This property can be used in conjunction with
[Mouse.Y](Mouse.md) to produce a [Vector2](../datatypes/Vector2.md) representing the mouse's
position:

```lua
local position = Vector2.new(mouse.X, mouse.Y)
```

This property does not fire [Changed](Object.md) or the signal
returned from
[GetPropertyChangedSignal](Object.md). Use
the [Mouse.Move](Mouse.md) event instead.


**Code Samples:** ["normalized-mouse-position"]

**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

### Mouse.Y

Describes the Y (vertical) component of the mouse's screen position.


When detecting changes in the mouse's position on-screen, it is
recommended that you use [ContextActionService:BindAction()](ContextActionService.md) with
[UserInputType.MouseMovement](../enums/UserInputType.md) or
[UserInputService.InputChanged](UserInputService.md), which both describe the position of
the mouse using the [Position](InputObject.md) (a
[Vector3](https://create.roblox.com/docs/reference/engine/datatypes/Vector3.md%29) of an [InputObject](InputObject.md), instead of using this and
related properties.

The Y property describes the vertical component of the mouse's position on
the screen. The position is measured in pixels relative to the top left
corner, under the topbar. This property can be used in conjunction with
[Mouse.X](Mouse.md) to produce a [Vector2](../datatypes/Vector2.md) representing the mouse's
position:

```lua
local position = Vector2.new(mouse.X, mouse.Y)
```

This property does not fire [Changed](Object.md) or the signal
returned from
[GetPropertyChangedSignal](Object.md). Use
the [Mouse.Move](Mouse.md) event instead.


**Code Samples:** ["normalized-mouse-position"]

**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Input"]

## Events

### Mouse.Button1Down

Fires when the left mouse button is pressed.


This event fires when the player presses their left mouse button. Note
that this can be accessed from a [Tool](Tool.md); for example, when placed in
a [LocalScript](LocalScript.md), the code below prints `Button1Down` whenever the
left mouse button is pressed.

```lua
local tool = script.Parent  -- Make sure this is a Tool object

tool.Equipped:Connect(function(mouse)
	mouse.Button1Down:Connect(function()
		print("Button1Down")
	end)
end)
```

You can find out the position of the mouse in world space and if it's
pointing at any [BasePart](BasePart.md) using the [Hit](Mouse.md) and
[Target](Mouse.md) properties.


**Security:** None

**Capabilities:** ["Input"]

### Mouse.Button1Up

Fires when the left mouse button is released.


This event fires when the player releases their left mouse button. Note
that this can be accessed from a [Tool](Tool.md); for example, when placed in
a [LocalScript](LocalScript.md), the code below prints `Button1Up` whenever the left
mouse button is released.

```lua
local tool = script.Parent  -- Make sure this is a Tool object

tool.Equipped:Connect(function(mouse)
	mouse.Button1Up:Connect(function()
		print("Button1Up")
	end)
end)
```

You can find out the position of the mouse in world space and if it's
pointing at any [BasePart](BasePart.md) using the [Hit](Mouse.md) and
[Target](Mouse.md) properties.


**Security:** None

**Capabilities:** ["Input"]

### Mouse.Button2Down

Fires when the right mouse button is pressed.


This event fires when the player presses their right mouse button. Note
that this can be accessed from a [Tool](Tool.md); for example, when placed in
a [LocalScript](LocalScript.md), the code below prints `Button2Down` whenever the
right mouse button is pressed.

```lua
local tool = script.Parent  -- Make sure this is a Tool object

tool.Equipped:Connect(function(mouse)
	mouse.Button2Down:Connect(function()
		print("Button2Down")
	end)
end)
```

You can find out the position of the mouse in world space and if it's
pointing at any [BasePart](BasePart.md) using the [Hit](Mouse.md) and
[Target](Mouse.md) properties.


**Security:** None

**Capabilities:** ["Input"]

### Mouse.Button2Up

Fired when the right mouse button is released.


This event fires when the player releases their right mouse button. Note
that this can be accessed from a [Tool](Tool.md); for example, when placed in
a [LocalScript](LocalScript.md), the code below prints `Button2Up` whenever the
right mouse button is released.

```lua
local tool = script.Parent  -- Make sure this is a Tool object

tool.Equipped:Connect(function(mouse)
	mouse.Button2Up:Connect(function()
		print("Button2Up")
	end)
end)
```

You can find out the position of the mouse in world space and if it's
pointing at any [BasePart](BasePart.md) using the [Hit](Mouse.md) and
[Target](Mouse.md) properties.


**Security:** None

**Capabilities:** ["Input"]

### Mouse.Idle

Fired during every heartbeat that the mouse isn't being passed to another
mouse event.


Fired during every heartbeat that the mouse isn't being passed to another
mouse event.

Note, this event should not be used to determine when the mouse is still.
As it fires every heartbeat it will fire between [Mouse.Move](Mouse.md)
events.

For information on how to obtain the [Mouse](Mouse.md) object, please see the
[Mouse](Mouse.md) page.

Developers can find out the position of the mouse in world-space, and if
it is pointing at any [BasePart](BasePart.md) using the [Mouse.Hit](Mouse.md) and
[Mouse.Target](Mouse.md) properties.

Note, developers are recommended to use [UserInputService](UserInputService.md) instead
of the [Mouse](Mouse.md) object in new work.


**Code Samples:** ["Mouse-Idle1"]

**Security:** None

**Capabilities:** ["Input"]

### Mouse.KeyDown

Fires when a Key is pressed.


This event fires when a Key is pressed, with the passed argument being the
key that was pressed.

Note:

- Not all keys generate this event. However, you can get around this with
  a few of the keys, "/" for example, by using the [Mouse.KeyUp](Mouse.md)
  event.
- Some keys generate the same string as other keys.
- It's possible for the string to be empty (possibly due to "\0" key
  code).


**Code Samples:** ["Mouse-KeyDown1"]

**Parameters**

- key (`string`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** Mouse events have been superseded by `Class.UserInputService` which should
be used in all new work.


**Security:** None

**Capabilities:** ["Input"]

### Mouse.keyDown

**Parameters**

- key (`string`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This event is a deprecated variant of `Class.Mouse.KeyDown` which has also
been deprecated. Neither event should be used in new work.


**Security:** None

**Capabilities:** ["Input"]

### Mouse.KeyUp

Fires when a Key is released.


This event is fired when a Key is released, with the passed argument being
the key that was released.

Note:

- Not all keys generate this event. However, you can get around this with
  a few of the keys, "/" for example, by using the
  [[API:Class/Mouse/KeyUp|KeyUp]] event.
- Some keys generate the same string as other keys.
- It's possible for the string to be empty (possibly due to "\0" key
  code).


**Code Samples:** ["Mouse-KeyUp1"]

**Parameters**

- key (`string`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** Mouse events have been superseded by `Class.UserInputService` which should
be used in all new work.


**Security:** None

**Capabilities:** ["Input"]

### Mouse.Move

Fired when the mouse is moved.


Fired when the mouse is moved.

Note, this event is fired when the mouse's position is updated, therefore
it will fire repeatedly while being moved.

For information on how to obtain the [Mouse](Mouse.md) object, please see the
[Mouse](Mouse.md) page.

Developers can find out the position of the mouse in world-space, and if
it is pointing at any [BasePart](BasePart.md) using the [Mouse.Hit](Mouse.md) and
[Mouse.Target](Mouse.md) properties.

```
mouse.Move:Connect(function()
	local position = mouse.Hit.p
	local target = mouse.Target
	print(target, position)
end)
```

Note, developers are recommended to use [UserInputService](UserInputService.md) instead
of the [Mouse](Mouse.md) object in new work.


**Code Samples:** ["move-parts-with-the-mouse"]

**Security:** None

**Capabilities:** ["Input"]

### Mouse.WheelBackward

Fires when the mouse wheel is scrolled backwards.


The WheelBackward event fires when the mouse wheel is scrolled backwards.
Possible uses for this event include toggling a gun's scope in a first
person shooter (FPS) or zooming the player's camera.

This can be used alongside the scrolling forward event,
[Mouse.WheelForward](Mouse.md).

For information on how to obtain the [Mouse](Mouse.md) object, please see the
[Mouse](Mouse.md) page.

Note, developers are recommended to use [UserInputService](UserInputService.md) instead
of the [Mouse](Mouse.md) object in new work.


**Code Samples:** ["Mouse-WheelBackward1"]

**Security:** None

**Capabilities:** ["Input"]

### Mouse.WheelForward

Fires when the mouse wheel is scrolled forwards.


The WheelForward event fires when the mouse wheel is scrolled forwards.
Possible uses for this event include toggling a gun's scope in a first
person shooter (FPS) or zooming the player's camera.

This can be used alongside the scrolling backward event,
[Mouse.WheelBackward](Mouse.md).

For information on how to obtain the [Mouse](Mouse.md) object, please see the
[Mouse](Mouse.md) page.

Note, developers are recommended to use [UserInputService](UserInputService.md) instead
of the [Mouse](Mouse.md) object in new work.


**Code Samples:** ["Mouse-WheelForward1"]

**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#mouse) — 22 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
