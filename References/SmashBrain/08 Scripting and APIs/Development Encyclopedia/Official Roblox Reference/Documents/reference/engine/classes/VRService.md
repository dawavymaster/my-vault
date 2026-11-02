---
title: VRService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VRService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VRService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VRService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VRService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service responsible for handling interactions between Roblox and Virtual
Reality (VR).


**VRService** is responsible for handling interactions between Roblox and
Virtual Reality (VR). Its methods, properties, and events help you provide the
best experience for end users seeking to experience Roblox on VR devices.

See [VR Guidelines](../../../production/publishing/vr-guidelines.md) for more
information on publishing an experience for VR devices.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

**Code Samples:** ["VRService"]

## Properties

### VRService.AutomaticScaling

Automatically adjusts scaling in VR to align the player with their avatar.


When set to [VRScaling.World](../enums/VRScaling.md), [Camera.HeadScale](Camera.md) adjusts so
that the scale of the world is seen from the avatar's perspective. A
player with a small avatar will perceive the objects around them as larger
than a player with a large avatar will.


**Type:** VRScaling

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### VRService.AvatarGestures

When true, a VR player will be able to animate their hands and head using
their controllers and headset.


When set to true, a VR player will be able to animate their hands and head
using their controllers and headset. Set this to `false` for experiences
where VR hand and head tracking conflicts with custom game mechanics, such
as bespoke avatar rigs or weapon systems incompatible with IK-driven
gestures.

This property must be set on the server.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### VRService.ControllerModels

Controls whether and how the player's VR hand controllers are rendered in
the experience.


Controls how the models representing the player's VR hand controllers are
displayed ([VRControllerModelMode](https://create.roblox.com/docs/reference/engine/enums/VRControllerModelMode.md%29). When set to
[Transparent](../enums/VRControllerModelMode.md), the controller
models are shown with transparency; when set to
[Disabled](../enums/VRControllerModelMode.md), the controller models are
not rendered.

Defaults to [Transparent](../enums/VRControllerModelMode.md).


**Type:** VRControllerModelMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### VRService.FadeOutViewOnCollision

When true, a VR player's view will fade to black when their head collides
with an object.


When true, a VR player's view fades to black when their head collides with
an object. This property prevents players from being able to see through
walls while in VR. The default value is true.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### VRService.GuiInputUserCFrame

Describes what [UserCFrame](../enums/UserCFrame.md) is responsible for input in VR.


This property describes what [UserCFrame](../enums/UserCFrame.md) is responsible for input in
VR. For instance, if a VR headset is responsible, the value of this
property will be [UserCFrame.Head](../enums/UserCFrame.md).

To check if Roblox detects any VR devices, which would be responsible for
input in VR, you can check the [VREnabled](VRService.md)
property.


**Code Samples:** ["VRService-GuiInputUserCFrame"]

**Type:** UserCFrame

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### VRService.LaserPointer

Controls whether and how the VR laser pointer used to interact with the
user interface is displayed.


Controls the mode of the laser pointer that a VR player uses to point at
and interact with the user interface ([VRLaserPointerMode](https://create.roblox.com/docs/reference/engine/enums/VRLaserPointerMode.md%29). Set it
to [Disabled](../enums/VRLaserPointerMode.md) to hide the laser pointer,
[Pointer](../enums/VRLaserPointerMode.md) to show a single pointer, or
[DualPointer](../enums/VRLaserPointerMode.md) to show a pointer for
each hand.

Defaults to [Pointer](../enums/VRLaserPointerMode.md).


**Type:** VRLaserPointerMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### VRService.ThirdPersonFollowCamEnabled

Indicates whether the third-person follow camera is enabled for the VR
user.


Read-only. Indicates whether the third-person follow camera is enabled for
the VR user. Its value mirrors the user's VR comfort setting and updates
automatically whenever the user changes that setting, firing a changed
signal so that scripts can respond. It cannot be set from a script.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### VRService.VREnabled

Describes whether the user is using a virtual reality device.


This property describes whether the user is using a virtual reality (VR)
device.

If a VR device is enabled, you can interact with its location and movement
through methods such as [UserInputService:GetUserCFrame()](UserInputService.md). You can
also react to VR device movement using the
[UserInputService.UserCFrameChanged](UserInputService.md) event.

```lua
local UserInputService = game:GetService("UserInputService")

local isUsingVR = UserInputService.VREnabled
if isUsingVR then
	print("User is using a VR headset!")
else
	print("User is not using a VR headset!")
end
```

This property can only be used in a [LocalScript](LocalScript.md).

#### See Also

- [Camera.HeadLocked](Camera.md)
- [UserInputService:GetUserCFrame()](UserInputService.md)
- [UserInputService.UserCFrameChanged](UserInputService.md)


**Code Samples:** ["UserInputService-UserCFrameChanged"]

**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

## Methods

### VRService:GetTouchpadMode

Returns the VRTouchpadMode indicating the mode of a specified VRTouchpad.


This method returns the [VRTouchpadMode](../enums/VRTouchpadMode.md) indicating the mode of a
specified [VRTouchpad](../enums/VRTouchpad.md). The returned mode indicates how the user
interacts with their touchpad to play the game.

This can also be used alongside the several [UserInputService](UserInputService.md) VR
methods and events.

This method will only work when used in a [LocalScript](LocalScript.md).


**Code Samples:** ["VRService-GetTouchpadMode"]

**Parameters**

- pad (`VRTouchpad`): The specified [VRTouchpad](../enums/VRTouchpad.md).


**Returns**

- result (`VRTouchpadMode`): The mode of the specified [VRTouchpad](../enums/VRTouchpad.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### VRService:GetUserCFrame

Returns a CFrame describing the position &amp; orientation of a specified
virtual reality device as an offset from a point in real world space.


This method returns a [CFrame](../datatypes/CFrame.md) describing the position and
orientation of a specified virtual reality (VR) device as an offset from a
point in real world space. This method should be used when implementing VR
compatibility into a game to obtain and track the movement of a connected
VR device.

By using the method, developers can implement features such as
re-positioning the user's in-game character corresponding to the location
of a connected VR device. This can be done by changing the _CFrame_ of the
user's in-game character to match the _CFrame_ of the specified VR device
using the UserCFrame enum and _CFrame_ value arguments passed by the
event.

[VRService](VRService.md) also provides a
[UserCFrameChanged](VRService.md) event that
automatically fires when the [CFrame](../datatypes/CFrame.md) of connected VR device
changes, so long it is used in a [LocalScript](LocalScript.md).

This method will only work when used in a [LocalScript](LocalScript.md).


**Code Samples:** ["VRService-GetUserCFrame"]

**Parameters**

- type (`UserCFrame`): The specified [UserCFrame](../enums/UserCFrame.md).


**Returns**

- result (`CFrame`): A [CFrame](../datatypes/CFrame.md) describing the position and orientation of the
specified VR device as an offset from a point in real-world space.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### VRService:GetUserCFrameEnabled

Returns true if the specified [UserCFrame](../enums/UserCFrame.md) is available to be
listened to.


This method returns true if the specified [UserCFrame](../enums/UserCFrame.md) virtual
reality device (VR) is available to be listened to. It can be used to
determine whether a specified VR device, such as [UserCFrame.Head](../enums/UserCFrame.md),
is connected to the user's game.

This can also be used alongside the several [UserInputService](UserInputService.md) VR
methods and events.

This method will only work when used in a [LocalScript](LocalScript.md).


**Code Samples:** ["VRService-GetUserCFrameEnabled"]

**Parameters**

- type (`UserCFrame`): The specified type of VR device.


**Returns**

- result (`boolean`): A boolean indicating whether the specified VR device is enabled
(`true`) or disabled (`false`).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### VRService:RecenterUserHeadCFrame

Re-centers the [CFrame](../datatypes/CFrame.md) to the current location of the VR headset
being worn by the user.


This method re-centers the [CFrame](../datatypes/CFrame.md) of the user's head to the
current location of the VR headset being worn by the user. It can be used
to ensure that the user's in-game head is positioned according to the
location of the user's VR headset.

This behaves identically to
[UserInputService:RecenterUserHeadCFrame()](UserInputService.md).

This method will only work when used in a [LocalScript](LocalScript.md).


**Code Samples:** ["VRService-RecenterUserHeadCFrame"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### VRService:RequestNavigation

Requests navigation to the specified [CFrame](../datatypes/CFrame.md) using the specified
[UserCFrame](../enums/UserCFrame.md) as the origin for the visualizer parabola.


This method requests navigation to the specified [CFrame](../datatypes/CFrame.md) using
the specified [UserCFrame](../enums/UserCFrame.md) as the origin for the visualizer parabola.
It can be used to incorporate virtual reality (VR) into your game by
providing a means to visualize a navigation path from the user's VR device
to a destination.

[VRService](VRService.md) has a similar event,
[NavigationRequested](VRService.md), used to detect
such requests. This can also be used alongside the several
[UserInputService](UserInputService.md) VR methods and events.

This method will only work when used in a [LocalScript](LocalScript.md).


**Code Samples:** ["VRService-RequestNavigation"]

**Parameters**

- cframe (`CFrame`): The specified [CFrame](../datatypes/CFrame.md) coordinates.


- inputUserCFrame (`UserCFrame`): The VR device for which the navigation is requested.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### VRService:SetTouchpadMode

Sets the mode of the specified [VRTouchpad](../enums/VRTouchpad.md) to the specified
[VRTouchpadMode](../enums/VRTouchpadMode.md).


This method sets the mode of the specified [VRTouchpad](../enums/VRTouchpad.md) to the
specified [VRTouchpadMode](../enums/VRTouchpadMode.md). It can be used to change the user's
virtual reality (VR) touchpad mode so that the user interacts with the
game differently using the touchpad.

This can also be used alongside the several [UserInputService](UserInputService.md) VR
methods and events.

This method will only work when used in a [LocalScript](LocalScript.md).


**Code Samples:** ["VRService-SetTouchpadMode"]

**Parameters**

- pad (`VRTouchpad`): The specified [VRTouchpad](../enums/VRTouchpad.md) you want to set the mode
of.


- mode (`VRTouchpadMode`): The mode you want to set the specified [VRTouchpad](../enums/VRTouchpad.md)
to.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

## Events

### VRService.NavigationRequested

Fired when navigation is requested from [VRService](VRService.md).


This event fires when navigation is requested from [VRService](VRService.md) for a
specified [UserCFrame](../enums/UserCFrame.md) VR device. It fires with a [CFrame](../datatypes/CFrame.md)
coordinate and the specified [UserCFrame](../enums/UserCFrame.md) indicating the device
requesting the navigation.

This event can be used alongside [UserInputService](UserInputService.md) service events
and methods.

Since this event fires locally, it can only be used in a
[LocalScript](LocalScript.md).


**Code Samples:** ["VRService-NavigationRequested"]

**Parameters**

- cframe (`CFrame`): The requested [CFrame](../datatypes/CFrame.md) coordinates.


- inputUserCFrame (`UserCFrame`): Indicates the VR device for which navigation is requested.


**Security:** None

**Capabilities:** ["Input"]

### VRService.TouchpadModeChanged

Fires if the [VRTouchpadMode](../enums/VRTouchpadMode.md) of a [VRTouchpad](../enums/VRTouchpad.md) is changed.


This event fires if the [VRTouchpadMode](../enums/VRTouchpadMode.md) of a [VRTouchpad](../enums/VRTouchpad.md) is
changed. You can use this event to track the states of VR touchpads
connected via the user's client.

This event can be used alongside [UserInputService](UserInputService.md) service events
and methods.

Since this event fires locally, it can only be used in a
[LocalScript](LocalScript.md).


**Code Samples:** ["VRService-TouchpadModeChanged"]

**Parameters**

- pad (`VRTouchpad`): The touchpad that changed mode.


- mode (`VRTouchpadMode`): The new mode.


**Security:** None

**Capabilities:** ["Input"]

### VRService.UserCFrameChanged

Fires when a [UserCFrame](../enums/UserCFrame.md) is changed.


This event fires when a [UserCFrame](../enums/UserCFrame.md) is changed, for instance when
the user moves a connected VR device. It can be used alongside
[GetUserCFrame()](VRService.md) to track the
[CFrame](../datatypes/CFrame.md) coordinates of a VR device, and when it changes/moves.
It can also be used alongside [UserInputService](UserInputService.md) service events and
methods.

Since this event fires locally, it can only be used in a
[LocalScript](LocalScript.md).


**Code Samples:** ["VRService-UserCFrameChanged"]

**Parameters**

- type (`UserCFrame`): The type of VR device that changed.


- value (`CFrame`): The updated [CFrame](../datatypes/CFrame.md) coordinates of the VR device after the
change.


**Security:** None

**Capabilities:** ["Input"]

### VRService.UserCFrameEnabled

Fires when a [UserCFrame](../enums/UserCFrame.md) is enabled or disabled.


This event fires when a [UserCFrame](../enums/UserCFrame.md) is enabled or disabled. It can
be used alongside
[GetUserCFrameEnabled()](VRService.md) to track
whether a specified [UserCFrame](../enums/UserCFrame.md) is enabled, and when its
state changes. It can also be used alongside [UserInputService](UserInputService.md)
service events and methods.

Since this event fires locally, it can only be used in a
[LocalScript](LocalScript.md).


**Code Samples:** ["VRService-UserCFrameEnabled"]

**Parameters**

- type (`UserCFrame`): The [UserCFrame](../enums/UserCFrame.md) getting enabled or disabled.


- enabled (`boolean`): A boolean indicating whether the [UserCFrame](../enums/UserCFrame.md) is
enabled (`true`) or disabled (`false`).


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#vrservice) — 18 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
