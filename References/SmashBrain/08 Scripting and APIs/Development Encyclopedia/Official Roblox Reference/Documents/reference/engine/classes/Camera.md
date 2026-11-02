---
title: Camera — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Camera.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Camera

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A class which defines a view of the 3D world.


The `Camera` object defines a view of the 3D world. In a running experience,
each client has its own `Camera` object which resides in that client's local
[Workspace](Workspace.md), accessible through the [Workspace.CurrentCamera](Workspace.md)
property.

The most important camera properties are:

- [CFrame](Camera.md) which represents the position and orientation
  of the camera.

- [CameraType](Camera.md) which is read by the experience's
  camera scripts and determines how the camera should update each frame.

- [CameraSubject](Camera.md) which is read by the experience's
  camera scripts and determines what object the camera should follow.

- [FieldOfView](Camera.md) which represents the visible extent
  of the observable world.

- [Focus](Camera.md) which represents the point the camera is looking
  at. It's important this property is set, as certain visuals will be more
  detailed and will update more frequently depending on how close they are to
  the focus point.

See [Customizing the Camera](https://create.roblox.com/docs/workspace/camera) for more
information on how to adjust and customize the camera's behavior.

#### Storing Multiple Cameras

Note that when changing [Workspace.CurrentCamera](Workspace.md) to a new
[Camera](Camera.md), all other [Cameras](Camera.md) directly descending from
[Workspace](Workspace.md) will be destroyed. If you need to store multiple cameras and
swap between them on demand, it's recommended that you store them in a
[Folder](Folder.md) or [Model](Model.md) under [Workspace](Workspace.md), inside which they
will remain even when [CurrentCamera](Workspace.md) is
changed.


**Inherits:** [PVInstance](PVInstance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Properties

### Camera.CameraSubject

The [Humanoid](Humanoid.md) or [BasePart](BasePart.md) that is the [Camera](Camera.md)
subject.


`CameraSubject` accepts a variety of [Instances](Instance.md). The
default camera scripts respond differently to the available settings:

- By default, the camera scripts follow the local character's
  [Humanoid](Humanoid.md), factoring in the humanoid's current state and
  [Humanoid.CameraOffset](Humanoid.md).

- When set to a [BasePart](BasePart.md), the camera scripts follow its position,
  with a vertical offset in the case of [VehicleSeats](VehicleSeat.md).

`CameraSubject` cannot be set to `nil`. Attempting to do so will revert it
to its previous value.

To restore `CameraSubject` to its default value, set it to the local
character's [Humanoid](Humanoid.md):


**Code Samples:** ["Camera-CameraSubject"]

**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.CameraType

Specifies the [CameraType](../enums/CameraType.md) to be read by the camera scripts.


The default Roblox camera scripts have several built-in behaviors. Setting
this property toggles between the various [CameraType](../enums/CameraType.md) behaviors.
Note that some camera types require a valid
[CameraSubject](Camera.md) to work correctly.

The default camera scripts will not move or update the camera if
`CameraType` is set to [CameraType.Scriptable](../enums/CameraType.md). For more information
on positioning and orienting the camera manually, see
[CFrame](Camera.md).

For all `CameraType` settings **except** [CameraType.Scriptable](../enums/CameraType.md), the
[CameraSubject](Camera.md) property represents the object
whose position the camera's [Focus](Camera.md) is set to.


**Type:** CameraType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.CFrame

The [CFrame](../datatypes/CFrame.md) of the [Camera](Camera.md), defining its position and
orientation in the 3D world.


This property is the [CFrame](../datatypes/CFrame.md) of the [Camera](Camera.md), defining its
position and orientation in the 3D world. Note that some transformations,
such as the rotation of the head when using VR devices, are not reflected
in this property, so you should use
[GetRenderCFrame()](Camera.md) to obtain the "true"
[CFrame](../datatypes/CFrame.md) of the camera.

You can move the camera by setting this property. However, the default
camera scripts also set it, so you should either:

- Set the camera [CameraType](Camera.md) to
  [CameraType.Scriptable](../enums/CameraType.md) so that the default camera scripts will not
  update the camera's [CFrame](../datatypes/CFrame.md). This method is simplest and
  recommended in most cases.

- Completely replace the default camera scripts with alternatives. This
  approach is only recommended if you do not need any default camera
  functionality.

The most intuitive way to position and orient the [Camera](Camera.md) is by
using the [CFrame.lookAt()](../datatypes/CFrame.md) constructor. In the following
example, the [Camera](Camera.md) is positioned at
[Vector3.new(0, 10, 0)](../datatypes/Vector3.md) and is oriented to be looking towards
[Vector3.new(10, 0, 0)](../datatypes/Vector3.md).

```lua
local camera = workspace.CurrentCamera
camera.CameraType = Enum.CameraType.Scriptable

local pos = Vector3.new(0, 10, 0)
local lookAtPos = Vector3.new(10, 0, 0)

camera.CFrame = CFrame.lookAt(pos, lookAtPos)
```

Although the camera can be placed in the manner demonstrated above, you
may want to animate it to move smoothly from one [CFrame](../datatypes/CFrame.md) to
another. For this, you can either:

- Set the camera's position/orientation every frame with
  [RunService:BindToRenderStep()](RunService.md) and the [CFrame:Lerp()](../datatypes/CFrame.md)
  method.
- Create and play a [Tween](Tween.md) that animates the position/orientation
  of the camera:

  ```lua
  local Players = game:GetService("Players")
  local TweenService = game:GetService("TweenService")

  local camera = workspace.CurrentCamera
  camera.CameraType = Enum.CameraType.Scriptable

  local player = Players.LocalPlayer
  local character = player.Character
  if not character or character.Parent == nil then
  	character = player.CharacterAdded:Wait()
  end

  local pos = camera.CFrame * Vector3.new(0, 20, 0)
  local lookAtPos = character.PrimaryPart.Position
  local targetCFrame = CFrame.lookAt(pos, lookAtPos)

  local tween = TweenService:Create(camera, TweenInfo.new(2), {CFrame = targetCFrame})

  tween:Play()
  ```


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Camera.CoordinateFrame

The old version of the [CFrame](Camera.md) property which
functions identically to it.

This item should be used in a [LocalScript](LocalScript.md) in order to work as
expected online.


**Type:** CFrame

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.Camera.CFrame` which should be
used in all new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Camera.DiagonalFieldOfView

Sets the angle of the camera's diagonal field of view.


Sets how many degrees in the diagonal direction (from one corner of the
viewport to its opposite corner) the camera can view. See
[FieldOfView](Camera.md) for a more general explanation of
field of view.

Note that `DiagonalFieldOfView` represents the field of view that is
visible by the [Camera](Camera.md) rendering into the fullscreen area which may
be occluded by notches or screen cutouts on some devices. See
[ViewportSize](Camera.md) for more information.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Camera.FieldOfView

Sets the angle of the camera's vertical field of view.


The `FieldOfView` (FOV) property sets how many degrees in the vertical
direction the camera can view. This property is clamped between `1` and
`120` degrees and defaults at `70`. Very low or very high fields of view
are not recommended as they can be disorientating to players.

Note that uniform scaling is enforced, meaning the vertical and horizontal
field of view are always related by the aspect ratio of the screen.

Suggested uses for `FieldOfView` include:

- Reducing FOV to give the impression of magnification, for example when
  using binoculars.
- Increasing FOV when the player is "sprinting" to give the impression of
  a lack of control.

Note that `FieldOfView` represents the field of view that is visible by
the [Camera](Camera.md) rendering into the fullscreen area which may be
occluded by notches or screen cutouts on some devices. See
[ViewportSize](Camera.md) for more information.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.FieldOfViewMode

Determines the FOV value of the [Camera](Camera.md) that's invariant under
viewport size changes.


The camera's [FieldOfView](Camera.md) (FOV) must be updated
to reflect [ViewportSize](Camera.md) changes. The value of
`FieldOfViewMode` determines which FOV value will be kept constant.

For example, when this property is set to [FieldOfViewMode.Vertical](../enums/FieldOfViewMode.md),
the horizontal FOV is updated when the viewport is resized, but the
vertical FOV is kept constant. If this property is set to
[FieldOfViewMode.Diagonal](../enums/FieldOfViewMode.md), both horizontal and vertical FOV might be
changed to keep the diagonal FOV constant.


**Type:** FieldOfViewMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.Focus

Sets the area in 3D space that is prioritized by Roblox's graphical
systems.


Certain graphical operations the engine performs, such as updating
lighting, can take time or computational effort to complete. The camera's
`Focus` property tells the engine which area in 3D space to prioritize
when performing such operations. For example, dynamic lighting from
objects such as [PointLights](PointLight.md) may not render at distances
far from the focus.

The default Roblox camera scripts automatically set `Focus` to follow the
[CameraSubject](Camera.md) (usually a [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md%29).
However, `Focus` will **not** automatically update when
[CameraType](Camera.md) is set to
[CameraType.Scriptable](../enums/CameraType.md) or when the default camera scripts are not
being used. In these cases, you should update `Focus` every frame, using
[RunService:BindToRenderStep()](RunService.md) method at the
[RenderPriority.Camera](../enums/RenderPriority.md) priority.

`Focus` has no bearing on the position or orientation of the camera; see
[CFrame](Camera.md) for this.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Camera.focus

**Type:** CFrame

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.Camera.Focus|Focus` which
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Camera.HeadLocked

Toggles whether the camera will automatically track the head motion of a
player using a VR device.


Toggles whether the camera will automatically track the head motion of a
player using a VR device. When `true` (default), the engine combines
[CFrame](Camera.md) with the [UserCFrame](../enums/UserCFrame.md) of the user's head
to render the player's view with head tracking factored in. The view will
be rendered at the following [CFrame](../datatypes/CFrame.md):

```lua
local UserInputService = game:GetService("UserInputService")

local camera = workspace.CurrentCamera

local headCFrame = UserInputService:GetUserCFrame(Enum.UserCFrame.Head)
headCFrame = headCFrame.Rotation + headCFrame.Position * camera.HeadScale

-- This will be equivalent to Camera:GetRenderCFrame()
local renderCFrame = camera.CFrame * headCFrame
```

It is recommended to **not** disable this property for the following
reasons:

- Players may experience motion sickness if an equivalent head tracking
  solution is not added.
- The Roblox Engine performs latency optimizations when `HeadLocked` is
  true.

##### See Also

- [VRService:GetUserCFrame()](VRService.md) which can be used to obtain the
  [CFrame](../datatypes/CFrame.md) of the head.
- [VRService:RecenterUserHeadCFrame()](VRService.md) which is used to recenter the
  head to the current position and orientation of the VR device.
- The [GetRenderCFrame()](Camera.md) method which
  returns the [CFrame](Camera.md) combined with the
  [CFrame](../datatypes/CFrame.md) of the user's head.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.HeadScale

Sets the scale of the user's perspective of the world when using VR.


`HeadScale` is the scale of the user's perspective of the world when using
VR.

The size of 1 stud in VR is `0.3 meters / HeadScale`, meaning that larger
`HeadScale` values equate to the world looking smaller from the user's
perspective when using VR devices. For example, a part that's 1 stud tall
appears to be 0.6 meters tall to a VR player with a `HeadScale` of `0.5`.

This property is automatically controlled by
[VRService.AutomaticScaling](VRService.md) to align the player's perspective with
the size of their avatar. If you intend to control `HeadScale` yourself or
use custom characters, toggle [VRService.AutomaticScaling](VRService.md) to
[VRScaling.Off](../enums/VRScaling.md).

This property should not be confused with [Humanoid.HeadScale](Humanoid.md) which
is a [NumberValue](NumberValue.md) parented to a [Humanoid](Humanoid.md) to control its
scaling.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.MaxAxisFieldOfView

Sets the angle of the camera's field of view along the longest viewport
axis.


The `MaxAxisFieldOfView` property sets how many degrees along the longest
viewport axis the camera can view.

When the longest axis is the vertical axis, this property will behave
similar to the [FieldOfView](Camera.md) property. This is
generally the case when a device is in a portrait orientation. In a
landscape orientation, the longest axis will be the horizontal axis; in
this case, the property describes the horizontal field of view of the
[Camera](Camera.md).


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Camera

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Camera.NearPlaneZ

Describes the negative **Z** offset, in studs, of the camera's near
clipping plane.


The `NearPlaneZ` property describes how far away the camera's near
clipping plane is, in studs. The near clipping plane is a geometric plane
that sits in front of the camera's [CFrame](Camera.md). Anything
between this plane and the camera will not render, creating a cutaway view
when viewing objects at very short distances. The value of `NearPlaneZ`
varies across different platforms and is currently always between `-0.1`
and `-0.5`.

[Upstream media: Diagram showing how the NearPlaneZ clips (does not render) 3D content between the plane and the camera.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/Camera/NearPlaneZ.jpg)


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.ViewportSize

The dimensions of the device safe area on a Roblox client.


`ViewportSize` returns the dimensions of the device safe area on the
current screen. This area is a rectangle which includes the Roblox top bar
area but does not include any device notches or screen cutouts. The units
of `ViewportSize` are Roblox UI offset units which may be different from
native display pixels.

[Upstream media: Mobile device screen with cutout showing device safe area.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/Camera/DeviceSafeAreaVsFullscreen.png)

As noted above, `ViewportSize` is not equal to the fullscreen area size on
displays with cutouts or notches. To obtain the fullscreen area size on
all displays, you can query the
[AbsoluteSize](ScreenGui.md) property of a
[ScreenGui](ScreenGui.md) with [ScreenInsets](ScreenGui.md) set to
[None](../enums/ScreenInsets.md). See [ScreenInsets](../enums/ScreenInsets.md) for a more
information about how screen areas are defined.

Finally, note that `ViewportSize` is not the actual viewport size the
camera uses for rendering (the camera renders in the fullscreen area).
Also, the [FieldOfView](Camera.md) and
[DiagonalFieldOfView](Camera.md) properties are
based on the fullscreen area, not `ViewportSize`.

##### Camera Updates

Only the [Camera](Camera.md) currently referred to by
[Workspace.CurrentCamera](Workspace.md) has its `ViewportSize` updated each frame
during the [PreRender](RunService.md) step. The `ViewportSize`
of all other cameras in your experience won't be updated, including those
used for [ViewportFrames](ViewportFrame.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

### Camera.VRTiltAndRollEnabled

Toggles whether to apply tilt and roll from the
[CFrame](Camera.md) property while the player is using a VR
device.


This property toggles whether to apply tilt and roll from the
[CFrame](Camera.md) property while the player is using a VR
device.

To prevent motion sickness, the horizon should remain level. Tilting and
rolling the player's view while using a VR device can cause a disconnect
between the player's physical space and the virtual space they are
viewing. Changing the apparent downwards direction can cause players to
lose balance or experience dizziness.

For these reasons, it is generally advisable to leave this property
disabled, unless you have extensively tested your experience for these
effects. Even with tilt and roll enabled, you may want to ensure the
player always has a stable reference frame, such as the interior of a
vehicle or a floor that can help the player ground themselves in their
physical space.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### Camera:GetLargestCutoffDistance

Returns how much the [Camera](Camera.md) needs to be pushed towards its
[Focus](Camera.md) in order to make sure there is no obstructions
between the [Focus](Camera.md) and [CFrame](Camera.md).


This method is used by `PopperCam` in the default camera scripts to ensure
obstructions do not come between the [Camera](Camera.md) and its subject.

This method will check all [BaseParts](BasePart.md) and [Terrain](Terrain.md)
in the [Workspace](Workspace.md) with the following exceptions:

- Any [Instance](Instance.md) specified in the `ignoreList` (including its
  descendants) will be ignored
- [BaseParts](BasePart.md) with [BasePart.CanCollide](BasePart.md) set to false
  are ignored
- [BaseParts](BasePart.md) with a [BasePart.Transparency](BasePart.md) greater
  than 0.95 will be ignored Water [Terrain](Terrain.md) is ignored

Note, as this method requires an `ignoreList` to run, you should pass an
empty table when none is required.


**Parameters**

- ignoreList (`Instances`): An array of [Instances](Instance.md) to ignore. Descendants of these
instances will also be ignored.


**Returns**

- result (`float`): The distance, in studs, that the [Camera](Camera.md) needs to be pushed
towards its [Focus](Camera.md) to ensure there are no
obstructions between the [Focus](Camera.md) and
[CFrame](Camera.md) of the [Camera](Camera.md).


**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:GetPanSpeed

Returns the current 'pan' speed of the [Camera](Camera.md).


This method is broken and should not be used.

This method returns the current pan speed of the [Camera](Camera.md).

The pan speed of the [Camera](Camera.md) describes the speed at which the
[Camera](Camera.md) is rotating around its [Focus](Camera.md) around
the **Y** axis.


**Returns**

- result (`float`): The speed at which the [Camera](Camera.md) is rotating around its
[Focus](Camera.md) on the **Y** axis.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated and no longer works. It should not be used
in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:GetPartsObscuringTarget

Returns an array of [BaseParts](BasePart.md) that are obscuring the
lines of sight between the camera's [CFrame](Camera.md) and the
cast points.


This method returns an array of [BaseParts](BasePart.md) that are
obscuring the lines of sight between the camera's
[CFrame](Camera.md) and [Vector3](../datatypes/Vector3.md) positions in the
`castPoints` array. Any [Instances](Instance.md) included in the
`ignoreList` array will be ignored, along with their descendants.

The `castPoints` parameter is given as an array of [Vector3](../datatypes/Vector3.md)
positions. Note that the array of [BaseParts](BasePart.md) returned is
in an arbitrary order, and no additional raycast data is provided. If you
need data such as hit position, hit material, or surface normal, you
should opt for the [WorldRoot:Raycast()](WorldRoot.md) method.

```lua
local camera = workspace.CurrentCamera

local castPoints = {
	Vector3.new(0, 10, 0),
	Vector3.new(0, 15, 0)
}
local ignoreList = {}

local partsObscuringTarget = camera:GetPartsObscuringTarget(castPoints, ignoreList)
```

If [Terrain](Terrain.md) obscures a cast point, [BaseParts](BasePart.md)
obscuring the cast point between the obscuring [Terrain](Terrain.md) and the
cast point will not be returned.


**Parameters**

- castPoints (`Array`): An array of [Vector3](../datatypes/Vector3.md) positions of cast points.


- ignoreList (`Instances`): An array of [Instances](Instance.md) that should be ignored, along
with their descendants.


**Returns**

- result (`Instances`): An array of [BaseParts](BasePart.md) that obscure the lines of sight
between the camera's [CFrame](Camera.md) and the
`castPoints`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:GetRenderCFrame

Returns the actual [CFrame](../datatypes/CFrame.md)where the [Camera](Camera.md) is being
rendered, accounting for any roll applied and the impact of VR devices.


This method returns the actual [CFrame](../datatypes/CFrame.md) of the [Camera](Camera.md) as
it is rendered, including the impact of VR (VR head transformations are
not applied to the [CFrame](Camera.md) property, so it is best
practice to use [GetRenderCFrame()](Camera.md) to
obtain the "true" [CFrame](../datatypes/CFrame.md) of a player's view).

For example, when using VR, the [Camera](Camera.md) is actually rendered at the
following [CFrame](../datatypes/CFrame.md):

```lua
local UserInputService = game:GetService("UserInputService")

local camera = workspace.CurrentCamera

local headCFrame = UserInputService:GetUserCFrame(Enum.UserCFrame.Head)
headCFrame = headCFrame.Rotation + headCFrame.Position * camera.HeadScale
renderCFrame = camera.CFrame * headCFrame
```

The camera's render [CFrame](../datatypes/CFrame.md) will only be changed to account for
the head when the [HeadLocked](Camera.md) property is true.


**Returns**

- result (`CFrame`): The [CFrame](../datatypes/CFrame.md) the [Camera](Camera.md) is being rendered at.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:GetRoll

Returns in radians the current roll, or rotation around the camera's
Z-axis, applied to the [Camera](Camera.md) using
[SetRoll()](Camera.md).


This method returns, in radians, the current roll applied to the
[Camera](Camera.md) using [SetRoll()](Camera.md). Roll is defined
as rotation around the camera's Z-axis.

This method only returns roll applied using the
[SetRoll()](Camera.md) method. Roll manually applied to the
camera's [CFrame](Camera.md) is not accounted for. To obtain the
actual roll of the [Camera](Camera.md), including roll manually applied, you
can use the following snippet:


**Code Samples:** ["Camera-GetRoll1", "Camera-GetRoll"]

**Returns**

- result (`float`): The current roll applied by [SetRoll()](Camera.md), in
radians.


**Deprecation Message:** This method has been deprecated.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:GetTiltSpeed

Returns the current tilt speed of the [Camera](Camera.md).


This method is broken and should not be used.

This method returns the current tilt speed of the [Camera](Camera.md).

The tilt speed of the [Camera](Camera.md) describes the speed at which the
[Camera](Camera.md) is rotating around its [Focus](Camera.md) around
the camera's **X** axis.


**Returns**

- result (`float`): The speed at which the [Camera](Camera.md) is rotating around its
[Focus](Camera.md) around the camera's **X** axis.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated and no longer works.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:Interpolate

Tweens the [Camera](Camera.md) in a linear fashion towards a new
[CFrame](Camera.md) and [Focus](Camera.md) over a given
duration.


This method tweens the [Camera](Camera.md) in a linear fashion towards a new
[CFrame](Camera.md) and [Focus](Camera.md) over a given
duration, for example:

```lua
local camera = workspace.CurrentCamera
camera.CameraType = Enum.CameraType.Scriptable

camera:Interpolate(
	CFrame.new(0, 10, 100),
	CFrame.new(0, 0, 100),
	5
)
```

Throughout the tween, the camera's [CFrame](Camera.md) will be
orientated towards the camera's [Focus](Camera.md).

When the tween has completed, the camera's
[InterpolationFinished](Camera.md) event will
fire.

If this method is called while the [Camera](Camera.md) is already tweening, the
older tween will be stopped (without firing
[InterpolationFinished](https://create.roblox.com/docs/reference/engine/classes/Camera.md%29) and overridden
by the new tween.

Interpolate can only be used if the current
[CameraType](Camera.md) is `Scriptable`, regardless of
whether the default camera scripts are being used. If it is used with any
other [CameraType](Camera.md) an error will be thrown.

You are advised to use [TweenService](TweenService.md) to tween the [Camera](Camera.md)
instead as it is more reliable and offers a variety of easing styles. See
below for an example:

```lua
local TweenService = game:GetService("TweenService")

local camera = workspace.CurrentCamera
camera.CameraType = Enum.CameraType.Scriptable

local tween = TweenService:Create(
	camera,
	TweenInfo.new(5, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
	{
		CFrame = CFrame.new(0, 10, 100),
		Focus = CFrame.new(0, 0, 100)
	}
)

tween:Play()
```


**Parameters**

- endPos (`CFrame`): The [CFrame](../datatypes/CFrame.md) for the [Camera](Camera.md) to tween to.


- endFocus (`CFrame`): The [CFrame](../datatypes/CFrame.md) for the camera's [Focus](Camera.md) to
tween to.


- duration (`float`): The duration, in seconds, of the tween.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated. Instead use `Class.TweenService` to
smoothly animate the `Class.Camera`, see the code snippets below for an
example.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:PanUnits

Pans the [Camera](Camera.md) around the [Focus](Camera.md) in 45 degree
increments around the **Y** axis.


This method pans the [Camera](Camera.md) around the [Focus](Camera.md)
in 45 degree increments around the **Y** axis.

The rotation is applied to the camera's [CFrame](Camera.md)
property.

This method pans the [Camera](Camera.md) in 45 degree increments, for example:

```lua
workspace.CurrentCamera:PanUnits(1) -- 45 degrees
workspace.CurrentCamera:PanUnits(-2) -- -90 degrees
```

PanUnits does not require the [CameraType](Camera.md) to be
`Scriptable`.


**Parameters**

- units (`int`): The number of 45 degree increments by which to pan the [Camera](Camera.md).


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method was used for legacy camera controls and has since been
deprecated. Do not use in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:ScreenPointToRay

Creates a unit [Ray](../datatypes/Ray.md) from a position on the screen (in pixels),
at a set depth from the [Camera](Camera.md) orientated in the camera's
direction. Accounts for the GUI inset.


This method creates a unit [Ray](../datatypes/Ray.md) from a 2D position on the screen
(defined in pixels), accounting for the GUI inset. The [Ray](../datatypes/Ray.md)
originates from the [Vector3](../datatypes/Vector3.md) equivalent of the 2D position in
the world at the given depth (in studs) away from the [Camera](Camera.md).

As this method acknowledges the GUI inset, the offset applied to GUI
elements (such as from the top bar) is accounted for. This means the
screen position specified will start in the top left corner below the top
bar. For an otherwise identical method that does not account for the GUI
offset, use [ViewportPointToRay()](Camera.md).

As the [Ray](../datatypes/Ray.md) created is a unit ray, it is only one stud long. To
create a longer ray, you can do the following:

```lua
local camera = workspace.CurrentCamera
local length = 500
local unitRay = camera:ScreenPointToRay(100, 100)
local extendedRay = Ray.new(unitRay.Origin, unitRay.Direction * length)
```

This method only works for the current [Workspace](Workspace.md) camera. Other
cameras, such as those you create for a [ViewportFrame](ViewportFrame.md), have an
initial viewport size of 
`(1, 1)`
 and are
only updated after you set them to [Workspace.CurrentCamera](Workspace.md). The
mismatch in viewport size causes the camera to return a ray with an
incorrect [Ray.Direction](../datatypes/Ray.md).


**Parameters**

- x (`float`): The position on the **X** axis, in pixels, of the screen point at
which to originate the [Ray](../datatypes/Ray.md). This position accounts for the
GUI inset.


- y (`float`): The position on the **Y** axis, in pixels, of the screen point at
which to originate the [Ray](../datatypes/Ray.md). This position accounts for the
GUI inset.


- depth (`float`): The depth from the [Camera](Camera.md), in studs, from which to offset the
origin of the [Ray](../datatypes/Ray.md).


**Returns**

- result (`Ray`): A unit [Ray](../datatypes/Ray.md), originating from the equivalent
[Vector3](../datatypes/Vector3.md) world position of the given screen coordinates at
the given depth away from the [Camera](Camera.md). This ray is orientated
in the direction of the [Camera](Camera.md).


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Camera:SetCameraPanMode

Sets the [CameraPanMode](../enums/CameraPanMode.md) to be used by the [Camera](Camera.md) on mobile
devices.


This method sets the [CameraPanMode](../enums/CameraPanMode.md) to be used by the [Camera](Camera.md)
on mobile devices.

When the \*'EdgeBump' [CameraPanMode](../enums/CameraPanMode.md) is used, swipe to pan is
disabled and the edge bump camera controls are enabled.

SetCameraPan mode has no effect on Windows or Mac users.


**Parameters**

- mode (`CameraPanMode`): The [CameraPanMode](../enums/CameraPanMode.md) to set the [Camera](Camera.md) to.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been deprecated and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:SetRoll

Sets the current rotation applied around the camera's Z-axis.


This method is outdated and no longer considered best practice.

This method sets the current roll, in radians, of the [Camera](Camera.md). The
roll is applied after the [CFrame](Camera.md) and represents the
rotation around the camera's Z-axis.

For example, the following would invert the [Camera](Camera.md):

```lua
workspace.CurrentCamera:SetRoll(math.pi) -- math.pi radians = 180 degrees
```

SetRoll has no effect on any roll applied using the
[CFrame](Camera.md) property. Roll applied using SetRoll is not
reflected in the [CFrame](Camera.md) property but is reflected in
the [CFrame](../datatypes/CFrame.md) returned
by[GetRenderCFrame()](Camera.md).

This method can only be used when the [CameraType](Camera.md)
is set to `Scriptable`, regardless of whether the default camera scripts
are being used. If it is used with any other
[CameraType](Camera.md) a warning is given in the output.

Any roll applied using this method will be lost when the
[CameraType](Camera.md) is changed from `Scriptable`.

To obtain the roll set using this method use
[GetRoll()](Camera.md).

As this method is outdated, you are advised to instead apply roll to the
[Camera](Camera.md) using the [CFrame](Camera.md) property. For
example:

```lua
local currentCFrame = workspace.CurrentCamera.CFrame
local rollCFrame = CFrame.Angles(0, 0, roll)
workspace.CurrentCamera.CFrame = currentCFrame * rollCFrame
```


**Parameters**

- rollAngle (`float`): The roll angle, in radians, to be applied to the [Camera](Camera.md).


**Returns**

- result (`()`): 

**Deprecation Message:** This method has been deprecated. Instead use the
`Class.Camera.CFrame|CFrame` property to 'roll' the `Class.Camera`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:TiltUnits

Tilts the [Camera](Camera.md) around its [Focus](Camera.md) in 10
degree increments around the camera's **X** axis.


This method tilts the [Camera](Camera.md) by rotating it around the
[Focus](Camera.md) around the camera's **X** axis by a given
multiple of 10 degrees.

The rotation is applied to the camera's [CFrame](Camera.md)
property and is constrained between `-81.05` and `81.05` degrees.


**Parameters**

- units (`int`): The number of 10 degree units by which to tilt the [Camera](Camera.md).


**Returns**

- result (`boolean`): Whether the [Camera](Camera.md) tilt applied was constrained.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method was used for legacy camera controls and has been deprecated.
Do not use in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Camera:ViewportPointToRay

Creates a unit [Ray](../datatypes/Ray.md) from a position on the viewport (in pixels),
at a given depth from the [Camera](Camera.md), orientated in the camera's
direction. Does not account for the [CoreUISafeInsets](../enums/ScreenInsets.md)
inset.


This method creates a unit [Ray](../datatypes/Ray.md) from a 2D position in device
safe viewport coordinates, defined in pixels. The ray originates from the
[Vector3](../datatypes/Vector3.md) equivalent of the 2D position in the world at the given
depth (in studs) away from the [Camera](Camera.md).

As illustrated below, `(0, 0)` corresponds to the top‑left point of the
Roblox top bar. This means that the input 2D position does **not** account
for the [CoreUISafeInsets](../enums/ScreenInsets.md) inset, but it does account
for any [DeviceSafeInsets](../enums/ScreenInsets.md).

[Upstream media: Diagram showing the origin of the device safe area viewport coordinate system.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/Camera/ViewportPointToRayOrigin.png)

Note that UI instances use a different coordinate system
([GuiObject.AbsolutePosition](GuiObject.md) uses the
[CoreUISafeInsets](../enums/ScreenInsets.md) viewport coordinate system while this
method uses the [DeviceSafeInsets](../enums/ScreenInsets.md) viewport coordinate
system). If you would like to specify position in core UI coordinates,
please use [ScreenPointToRay()](Camera.md).

Also note that this method only works for the
[Workspace.CurrentCamera](Workspace.md) camera. Other cameras, such as those you
create for a [ViewportFrame](ViewportFrame.md), have an initial viewport size of
`(1, 1)` and are only updated after you set them to
[CurrentCamera](Workspace.md). The mismatch in viewport
size causes the camera to return a ray with an incorrect
[Ray.Direction](../datatypes/Ray.md).

This method can be used in conjunction with the
[ViewportSize](Camera.md) property to create a ray from the
centre of the screen, for example:

```lua
local camera = workspace.CurrentCamera

local viewportPoint = camera.ViewportSize / 2
local unitRay = camera:ViewportPointToRay(viewportPoint.X, viewportPoint.Y, 0)
```

As the [Ray](../datatypes/Ray.md) created is a unit ray, it is only one stud long. To
create a longer ray, you can do the following:

```lua
local camera = workspace.CurrentCamera

local length = 500
local viewportPoint = camera.ViewportSize / 2
local unitRay = camera:ViewportPointToRay(viewportPoint.X, viewportPoint.Y, 0)
local extendedRay = Ray.new(unitRay.Origin, unitRay.Direction * length)
```


**Parameters**

- x (`float`): The position on the **X** axis, in pixels, of the viewport point at
which to originate the [Ray](../datatypes/Ray.md), in device safe area
coordinates.


- y (`float`): The position on the **Y** axis, in pixels, of the viewport point at
which to originate the [Ray](../datatypes/Ray.md), in device safe area
coordinates.


- depth (`float`): The depth from the [Camera](Camera.md), in studs, from which to offset the
origin of the [Ray](../datatypes/Ray.md).


**Returns**

- result (`Ray`): A unit [Ray](../datatypes/Ray.md), originating from the equivalent
[Vector3](../datatypes/Vector3.md) world position of the given viewport coordinates at
the given depth away from the [Camera](Camera.md). This ray is orientated
in the direction of the [Camera](Camera.md).


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Camera:WorldToScreenPoint

Returns the screen location and depth of a [Vector3](../datatypes/Vector3.md) `worldPoint`
and whether this point is within the bounds of the screen. Accounts for
the GUI inset.


This method returns the screen location and depth of a [Vector3](../datatypes/Vector3.md)
`worldPoint` and whether this point is within the bounds of the screen.

This method takes in account the current GUI inset, such as the space
occupied by the top bar, meaning that the 2D position returned is in the
same term as GUI positions and can be used to place GUI elements. For an
otherwise identical method that ignores the GUI inset, see
[WorldToViewportPoint()](Camera.md).

```lua
local camera = workspace.CurrentCamera

local worldPoint = Vector3.new(0, 10, 0)
local vector, onScreen = camera:WorldToScreenPoint(worldPoint)

local screenPoint = Vector2.new(vector.X, vector.Y)
local depth = vector.Z
```

Note this method does not perform any raycasting and the boolean
indicating whether `worldPoint` is within the bounds of the screen will be
`true` regardless of whether the point is obscured by
[BaseParts](BasePart.md) or [Terrain](Terrain.md).


**Parameters**

- worldPoint (`Vector3`): The [Vector3](../datatypes/Vector3.md) world position.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- A [Vector3](../datatypes/Vector3.md) whose **X** and **Y** components represent the
  offset of the `worldPoint` from the top left corner of the screen,
  in pixels. The [Vector3](../datatypes/Vector3.md) **Z** component represents the
  depth of the `worldPoint` from the screen (in studs).

- A boolean indicating if the `worldPoint` is within the bounds of the
  screen.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Camera:WorldToViewportPoint

Returns the screen location and depth of a [Vector3](../datatypes/Vector3.md) `worldPoint`
and whether this point is within the bounds of the screen. Does not
account for the GUI inset.


This method returns the screen location and depth of a [Vector3](../datatypes/Vector3.md)
`worldPoint` and whether this point is within the bounds of the screen.

This method does not take in account the current GUI inset, such as the
space occupied by the top bar, meaning that the 2D position returned is
taken from the top left corner of the viewport. Unless you are using
[ScreenGui.IgnoreGuiInset](ScreenGui.md), this position is not appropriate for
placing GUI elements.

For an otherwise identical method that accounts for the GUI inset, see
[WorldToScreenPoint()](Camera.md).

```lua
local camera = workspace.CurrentCamera

local worldPoint = Vector3.new(0, 10, 0)
local vector, onScreen = camera:WorldToViewportPoint(worldPoint)

local viewportPoint = Vector2.new(vector.X, vector.Y)
local depth = vector.Z
```

Note this method does not perform any raycasting and the boolean
indicating whether `worldPoint` is within the bounds of the screen will be
`true` regardless of whether the point is obscured by
[BaseParts](BasePart.md) or [Terrain](Terrain.md).

##### ViewportFrame Cameras

Only [Workspace.CurrentCamera](Workspace.md) has its internal viewport dimensions
updated by the engine each frame. Cameras used inside a
[ViewportFrame](ViewportFrame.md) do not receive viewport updates, so the X and Y
components returned by this method will be in the range [0, 1] rather than
in pixels. In practice, this means the returned values can be used as
scale coordinates (for example,
[UDim2.fromScale(vector.X, vector.Y)](https://create.roblox.com/docs/reference/engine/datatypes/UDim2.md%29) to position GUI
elements relative to the ViewportFrame.


**Parameters**

- worldPoint (`Vector3`): The [Vector3](../datatypes/Vector3.md) world position.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- A [Vector3](../datatypes/Vector3.md) whose **X** and **Y** components represent the
  offset of the `worldPoint` from the top left corner of the viewport,
  in pixels for [Workspace.CurrentCamera](Workspace.md). For cameras inside a
  [ViewportFrame](ViewportFrame.md), the values are normalized to [0, 1]. The
  [Vector3](../datatypes/Vector3.md) **Z** component represents the depth of the
  `worldPoint` from the screen (in studs).

- A boolean indicating if the `worldPoint` is within the bounds of the
  screen.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Camera:ZoomToExtents

Adjusts the [CFrame](Camera.md) so that the specified bounding
box is fully visible within the camera's viewport.


This method adjusts the [CFrame](Camera.md) so that a specified
bounding box is fully visible within the camera's viewport, without
cropping any part of the box.

The bounding box is defined by its center and orientation
(`boundingBoxCFrame`) and its size (`boundingBoxSize`).

This can be used to focus the camera on a 3D object or model, such as when
framing content in a [ViewportFrame](ViewportFrame.md), taking screenshots, or
smoothly transitioning the camera to highlight specific content.

The method automatically accounts for the camera's field of view and
viewport aspect ratio to ensure the entire bounding box fits.


**Code Samples:** ["Camera-ZoomToExtents"]

**Parameters**

- boundingBoxCFrame (`CFrame`): The [CFrame](../datatypes/CFrame.md) representing the center and orientation of the
bounding box to fit into the viewport.


- boundingBoxSize (`Vector3`): The [Vector3](../datatypes/Vector3.md) size of the bounding box to fit into the
viewport.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

## Events

### Camera.InterpolationFinished

Fired when the [Camera](Camera.md) has finished interpolating
using[Interpolate()](Camera.md).


This event fires when the [Camera](Camera.md) has finished interpolating using
the [Camera:Interpolate()](Camera.md) method. It will not fire if a tween is
interrupted due to [Camera:Interpolate()](Camera.md) being called again.

You are advised to use [TweenService](TweenService.md) to animate the [Camera](Camera.md)
instead, as it is more reliable and provides more options for easing
styles.


**Deprecation Message:** This event has been deprecated. Instead use `Class.TweenService` to
smoothly animate the `Class.Camera`.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#camera) — 31 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
