---
title: DragDetector — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DragDetector.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DragDetector

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Instance which facilitates and encourages interaction with 3D objects in an
experience.


The [DragDetector](DragDetector.md) instance facilitates and encourages interaction with
3D objects in an experience, such as opening doors and drawers, sliding a part
around, and much more. Key features include:

- Place a [DragDetector](DragDetector.md) under any [BasePart](BasePart.md) or [Model](Model.md) to
  make it draggable via all inputs (mouse, touch, gamepad, and VR), all
  without a single line of code.

- Choose from several [DragStyle](DragDetector.md) options, define
  how the object responds to motion via
  [ResponseStyle](DragDetector.md), and optionally apply axis
  or movement limits.

- Scripts can respond to manipulation of dragged objects to drive UI or make
  logical decisions, such as adjusting the light level in a room based on a
  sliding wall switch dimmer.

- Players can manipulate anchored parts or models and they'll stay exactly
  where you put them upon release.

- [DragDetectors](DragDetector.md) work in Studio as long as you're **not**
  using the **Select**, **Move**, **Scale**, or **Rotate** tools, making it
  easier to test and adjust draggable objects while editing.

See the [3D Drag Detectors](../../../ui/3D-drag-detectors.md) guide for
details and usage examples.


**Inherits:** [ClickDetector](ClickDetector.md)

**Memory Category:** Instances

## Properties

### DragDetector.ActivatedCursorIcon

Sets the cursor icon to display when the mouse is activated over the
parent of this [DragDetector](DragDetector.md).


Sets the cursor icon to display when the mouse is activated over the
parent of this [DragDetector](DragDetector.md). If this property is left blank, the
detector will use the default icon.

To change the activated cursor icon, set this property to the asset ID of
the image you'd like to use.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.ActivatedCursorIconContent

Sets the cursor icon to display when the mouse is activated over the
parent of this [DragDetector](DragDetector.md). Only supports asset URIs


Sets the cursor icon to display when the mouse is activated over the
parent of this [DragDetector](DragDetector.md). If this property is left blank, the
detector will use the default icon.

To change the activated cursor icon, set this property to the asset ID of
the image you'd like to use. Only asset URIs are supported for this
property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.ApplyAtCenterOfMass

Whether constraint force is applied to the object's center of mass.


When false (default), constraint force is applied at the point the user
clicks on. When true, force is applied at the object's center of mass.
Only relevant if [ResponseStyle](DragDetector.md) is
[DragDetectorResponseStyle.Physical](../enums/DragDetectorResponseStyle.md) and the parent object is
unanchored.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics Response

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.Axis

The primary axis of motion, expressed relative to the reference frame.


The primary axis of motion, expressed relative to the reference frame. For
a [DragStyle](DragDetector.md) of
[DragDetectorDragStyle.TranslateLine](../enums/DragDetectorDragStyle.md), the direction of translation;
for [DragDetectorDragStyle.TranslatePlane](../enums/DragDetectorDragStyle.md), the normal to the plane
of motion; for [DragDetectorDragStyle.RotateAxis](../enums/DragDetectorDragStyle.md), the axis of 1D
rotation. Changing this value automatically updates
[Orientation](DragDetector.md) and vice versa.


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Directions

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics", "Input"]

### DragDetector.DragFrame

The [CFrame](../datatypes/CFrame.md) of the pivot, dependent on the drag detector's
[ReferenceInstance](DragDetector.md).


If [ReferenceInstance](DragDetector.md) is set, the
[CFrame](../datatypes/CFrame.md) of the pivot relative to the reference frame; otherwise,
the [CFrame](../datatypes/CFrame.md) of the pivot relative to its frame at the beginning
of the drag.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Dragged Amount

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.DragStyle

The paradigm used to generate proposed motion.


The paradigm used to generate proposed motion, given a stream of cursor
rays. See [DragDetectorDragStyle](../enums/DragDetectorDragStyle.md) for options.


**Type:** DragDetectorDragStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.Enabled

Whether the [DragDetector](DragDetector.md) responds to user input.


If true, the [DragDetector](DragDetector.md) responds to user input; if false, it
does not.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.GamepadModeSwitchKeyCode

During gamepad input, the modifier [KeyCode](../enums/KeyCode.md) for the secondary mode
of motion.


During gamepad input, the [KeyCode](../enums/KeyCode.md) for toggling the secondary mode
of motion. Only applies if the drag detector's
[DragStyle](DragDetector.md) has both primary and secondary
modes of motion.


**Type:** KeyCode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mode Switching

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.KeyboardModeSwitchKeyCode

During keyboard input, the modifier [KeyCode](../enums/KeyCode.md) for the secondary mode
of motion.


During keyboard input, the [KeyCode](../enums/KeyCode.md) for toggling the secondary mode
of motion. Only applies if the drag detector's
[DragStyle](DragDetector.md) has both primary and secondary
modes of motion.


**Type:** KeyCode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mode Switching

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.MaxDragAngle

Along with [MinDragAngle](DragDetector.md), impedes the
drag detector's attempts to generate motion.


If this is greater than [MinDragAngle](DragDetector.md),
translation will be clamped within that range.

This is not a constraint; it merely impedes the drag detector's attempts
to generate motion in order to remain within limits. See
[AddConstraintFunction()](DragDetector.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](DragDetector.md) is
[DragDetectorDragStyle.RotateAxis](../enums/DragDetectorDragStyle.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.MaxDragTranslation

Along with [MinDragTranslation](DragDetector.md),
impedes the drag detector's attempts to generate motion.


In any dimension, if this is greater than
[MinDragTranslation](DragDetector.md), translation
will be clamped within that range.

This is not a constraint; it merely impedes the drag detector's attempts
to generate motion in order to remain within limits. See
[AddConstraintFunction()](DragDetector.md) to
add custom constraint to a drag.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.MaxForce

Maximum force applied for the object to reach its goal.


Maximum force applied for the object to reach its goal. Only relevant if
[ResponseStyle](DragDetector.md) is
[DragDetectorResponseStyle.Physical](../enums/DragDetectorResponseStyle.md) and the parent object is
unanchored.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics Response

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.MaxTorque

Maximum torque applied for the object to reach its goal.


Maximum torque applied for the object to reach its goal. Only relevant if
[ResponseStyle](DragDetector.md) is
[DragDetectorResponseStyle.Physical](../enums/DragDetectorResponseStyle.md) and the parent object is
unanchored.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics Response

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.MinDragAngle

Along with [MaxDragAngle](DragDetector.md), impedes the
drag detector's attempts to generate motion.


If this is less than [MaxDragAngle](DragDetector.md),
translation will be clamped within that range.

This is not a constraint; it merely impedes the drag detector's attempts
to generate motion in order to remain within limits. See
[AddConstraintFunction()](DragDetector.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](DragDetector.md) is
[DragDetectorDragStyle.RotateAxis](../enums/DragDetectorDragStyle.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.MinDragTranslation

Along with [MaxDragTranslation](DragDetector.md),
impedes the drag detector's attempts to generate motion.


In any dimension, if this is less than
[MaxDragTranslation](DragDetector.md), translation
will be clamped within that range.

This is not a constraint; it merely impedes the drag detector's attempts
to generate motion in order to remain within limits. See
[AddConstraintFunction()](DragDetector.md) to
add custom constraint to a drag.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.Orientation

Specifies the **YXZ** rotation of axes of motion relative to the reference
frame.


Specifies the **YXZ** rotation of axes of motion relative to the reference
frame (does not change the orientation of the reference frame itself).
Linear translation and axial rotation will be on this reoriented **Y**
axis, and planar translation in the **XZ** plane. Changing this value
automatically updates [Axis](DragDetector.md) and vice versa.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Directions

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.PermissionPolicy

Controls the permission level for which players can interact with the
[DragDetector](DragDetector.md).


Controls the permission level for which players can interact with the
[DragDetector](DragDetector.md). Default is
[DragDetectorPermissionPolicy.Everybody](../enums/DragDetectorPermissionPolicy.md).


**Type:** DragDetectorPermissionPolicy

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.ReferenceInstance

An instance whose [CFrame](../datatypes/CFrame.md) is the reference frame for the drag
detector.


An instance whose [CFrame](../datatypes/CFrame.md) is the reference frame for the drag
detector. The [DragFrame](DragDetector.md) is expressed
relative to this [CFrame](../datatypes/CFrame.md) which may be retrieved via the
[GetReferenceFrame()](DragDetector.md) method.

If this instance is a [PVInstance](PVInstance.md), the reference frame will be its
pivot; if an [Attachment](Attachment.md), then its world [CFrame](../datatypes/CFrame.md). If it
is `nil` or neither of the former, the reference frame will be based on
the pivot of the drag detector's parent [BasePart](BasePart.md) or [Model](Model.md).


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.ResponseStyle

The paradigm used to move, or not move, the objects affected by the drag
detector.


Once the proposed motion has been computed and potentially constrained,
this is the paradigm used to move, or not move, the objects affected by
the [DragDetector](DragDetector.md). See [DragDetectorResponseStyle](../enums/DragDetectorResponseStyle.md) for
options.


**Type:** DragDetectorResponseStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.Responsiveness

Higher values cause the object to reach its goal more rapidly.


Higher values cause the object to reach its goal more rapidly. Only
relevant if [ResponseStyle](DragDetector.md) is
[DragDetectorResponseStyle.Physical](../enums/DragDetectorResponseStyle.md) and the parent object is
unanchored.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Physics Response

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.RunLocally

Whether user input on a [DragDetector](DragDetector.md) replicates to the server or
remains local to the specific client.


If false (default), the client sends replicated signals
([DragStart](DragDetector.md),
[DragContinue](DragDetector.md),
[DragEnd](https://create.roblox.com/docs/reference/engine/classes/DragDetector.md%29) to the server which processes cursor
rays, makes changes to the data model, and replicates them onwards to
clients.

If true, the client processes those signals itself and does not replicate
them to the server. Client [LocalScripts](LocalScript.md) may be used to
respond to these events and [RemoteEvents](RemoteEvent.md) may be used
to send any resulting changes that should be replicated to the server.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.SecondaryAxis

The secondary axis of the motion.


The secondary axis of the motion. Relates to orientation using the same
paradigm as [Attachments](Attachment.md).


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Directions

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics", "Input"]

### DragDetector.TrackballRadialPullFactor

If [DragStyle](DragDetector.md) is
[DragDetectorDragStyle.RotateTrackball](../enums/DragDetectorDragStyle.md), multiplier for adding a
radial pull rotation as a contribution to the total.


When the cursor is outside the trackball, the [DragDetector](DragDetector.md) can
apply a radial pull rotation that turns the ball as if it were trying to
roll out toward the cursor. This property is a 0 to 1 multiplier for
adding that rotation as a contribution to the total. Only relevant if
[DragStyle](DragDetector.md) is
[DragDetectorDragStyle.RotateTrackball](../enums/DragDetectorDragStyle.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.TrackballRollFactor

If [DragStyle](DragDetector.md) is
[DragDetectorDragStyle.RotateTrackball](../enums/DragDetectorDragStyle.md), multiplier for adding roll
rotation to the total.


When the cursor is outside the trackball, the [DragDetector](DragDetector.md) can
apply a roll rotation that turns the ball as if it were mounted on a vinyl
record facing the viewer. This property is a 0 to 1 multiplier for adding
that roll rotation to the total. Only relevant if
[DragStyle](DragDetector.md) is
[DragDetectorDragStyle.RotateTrackball](../enums/DragDetectorDragStyle.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.VRSwitchKeyCode

During VR input, the modifier [KeyCode](../enums/KeyCode.md) for the secondary mode of
motion.


During VR input, the [KeyCode](../enums/KeyCode.md) for toggling the secondary mode of
motion. Only applies if the drag detector's
[DragStyle](DragDetector.md) has both primary and secondary
modes of motion.


**Type:** KeyCode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mode Switching

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Input"]

### DragDetector.WorldAxis

The [Axis](DragDetector.md) expressed in world space.


The [Axis](DragDetector.md) expressed in world space. Relates to
orientation using the same paradigm as [Attachments](Attachment.md).


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Directions

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics", "Input"]

### DragDetector.WorldSecondaryAxis

The [SecondaryAxis](DragDetector.md) expressed in world
space.


The [SecondaryAxis](DragDetector.md) expressed in world
space. Relates to orientation using the same paradigm as
[Attachments](Attachment.md).


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Directions

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics", "Input"]

## Methods

### DragDetector:AddConstraintFunction

Adds a function to modify or constrain proposed motion.


Adds a function to modify or constrain proposed motion. The function takes
an input [CFrame](../datatypes/CFrame.md) of **proposed** motion and returns a
[CFrame](../datatypes/CFrame.md) of **modified** or unmodified motion. Both the input and
output are expressed relative to the reference frame. You can add multiple
functions which will be called in order by `priority`, passing the results
along in a chain.

To remove an added constraint function, call
[Disconnect()](../datatypes/RBXScriptConnection.md) on the returned
connection object.


**Parameters**

- priority (`int`): The order of priority for functions added via this method. Higher
values take precedence over lower values.


- function (`Function`): Function for modifying or constraining proposed motion. This function
takes an input [CFrame](../datatypes/CFrame.md) of **proposed** motion and returns a
[CFrame](../datatypes/CFrame.md) of **modified** or unmodified motion, both relative
to the reference frame.


**Returns**

- result (`RBXScriptConnection`): Use this connection object to remove the constraint function.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics", "Input"]

### DragDetector:GetReferenceFrame

Returns the reference [CFrame](../datatypes/CFrame.md) in which motion is expressed.


Returns the reference [CFrame](../datatypes/CFrame.md) in which motion is expressed; see
the [ReferenceInstance](DragDetector.md) property for
more details.


**Returns**

- result (`CFrame`): The reference [CFrame](../datatypes/CFrame.md) in which motion is expressed.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics", "Input"]

### DragDetector:RestartDrag

May be invoked from a script to restart the drag using new parameters.


May be invoked from a script to restart the drag using new parameters, if
parameters such as [DragStyle](DragDetector.md),
[Axis](DragDetector.md), or
[SecondaryAxis](DragDetector.md) change.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics", "Input"]

### DragDetector:SetDragStyleFunction

Passes a function to be used if and only if
[DragStyle](DragDetector.md) is set to
[DragDetectorDragStyle.Scriptable](../enums/DragDetectorDragStyle.md).


Passes a function to be used if and only if
[DragStyle](DragDetector.md) is set to
[DragDetectorDragStyle.Scriptable](../enums/DragDetectorDragStyle.md). The given function is called when
responding to a [DragContinue](DragDetector.md) signal, it
receives the signal's world space cursor ray with type [Ray](../datatypes/Ray.md), and
it returns a [CFrame](../datatypes/CFrame.md) containing the desired location and
orientation of the pivot in world space.

If the function returns `nil`, the object will not be moved. This is
useful if the script has not yet collected all the information it needs to
give the correct answer, or in temporary cases where you want the object
to stay where it is.


**Parameters**

- function (`Function`): Function for monitoring [DragContinue](DragDetector.md)
signals. This function receives the signal's world space cursor ray
and it returns a [CFrame](../datatypes/CFrame.md) containing the desired location and
orientation of the pivot in world space. If this function returns
`nil`, the object will not be moved.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics", "Input"]

### DragDetector:SetPermissionPolicyFunction

Passes a function to be used if and only if
[PermissionPolicy](DragDetector.md) is set to
[DragDetectorPermissionPolicy.Scriptable](../enums/DragDetectorPermissionPolicy.md).


Passes a function to be used if and only if
[PermissionPolicy](DragDetector.md) is set to
[DragDetectorPermissionPolicy.Scriptable](../enums/DragDetectorPermissionPolicy.md). The given function accepts
a [Player](Player.md) parameter for enabling/disabling the detector for a
specific player. It also receives a `part` parameter indicating which
specific [BasePart](BasePart.md) was clicked, such as one part within a draggable
[Model](Model.md); this is useful for enabling/disabling the detector based on
that part's [Name](Instance.md), [Color](BasePart.md),
[HasTag()](Instance.md) value, or other details.


**Code Samples:** ["DragDetector-SetPermissionPolicyFunction"]

**Parameters**

- function (`Function`): Function for setting the detector's interactivity. This function
accepts a [Player](Player.md) parameter for enabling/disabling the detector
for a specific player. It also receives a `part` parameter indicating
which specific [BasePart](BasePart.md) was clicked, such as one part within a
draggable [Model](Model.md); this is useful for enabling/disabling the
detector based on that part's [Name](Instance.md),
[Color](BasePart.md), [HasTag()](Instance.md)
value, or other details.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics", "Input"]

## Events

### DragDetector.DragContinue

Fires when a user continues dragging the object after
[DragStart](DragDetector.md) has been initiated.


Fires when a user continues dragging the object after
[DragStart](DragDetector.md) has been initiated.


**Parameters**

- playerWhoDragged (`Player`): The [Player](Player.md) who initiated the drag through
[DragStart](DragDetector.md) and is now continuing the
drag.


- cursorRay (`Ray`): [Ray](../datatypes/Ray.md) emanating from the cursor, aimed into the scene.


- viewFrame (`CFrame`): [CFrame](../datatypes/CFrame.md) of the user's [Camera](Camera.md).


- vrInputFrame (`OptionalCoordinateFrame`): If using a VR input device, the [CFrame](../datatypes/CFrame.md) of the hand holding
the cursor/pointer/controller.


- isModeSwitchKeyDown (`boolean`): If the drag detector's [DragStyle](DragDetector.md) has
both primary and secondary modes of motion, this parameter indicates
whether the user is pressing the modifier input defined through
[KeyboardModeSwitchKeyCode](DragDetector.md),
[GamepadModeSwitchKeyCode](DragDetector.md),
or [VRSwitchKeyCode](DragDetector.md).


**Security:** None

**Capabilities:** ["Physics", "Input"]

### DragDetector.DragEnd

Fires when a user stops dragging the object.


Fires when a user stops dragging the object.


**Parameters**

- playerWhoDragged (`Player`): The [Player](Player.md) who initiated the drag through
[DragStart](DragDetector.md) and has now ended (released)
the drag.


**Security:** None

**Capabilities:** ["Physics", "Input"]

### DragDetector.DragStart

Fires when a user starts dragging the object.


Fires when a user starts dragging the object.


**Parameters**

- playerWhoDragged (`Player`): [Player](Player.md) who initiated the drag.


- cursorRay (`Ray`): [Ray](../datatypes/Ray.md) emanating from the cursor, aimed into the scene.


- viewFrame (`CFrame`): [CFrame](../datatypes/CFrame.md) of the user's [Camera](Camera.md).


- hitFrame (`CFrame`): The hit frame of the cursor raycast that initiated the drag.


- clickedPart (`BasePart`): The part that was hit by the cursor raycast that initiated the drag.


- vrInputFrame (`OptionalCoordinateFrame`): If using a VR input device, the [CFrame](../datatypes/CFrame.md) of the hand holding
the cursor/pointer/controller.


- isModeSwitchKeyDown (`boolean`): If the drag detector's [DragStyle](DragDetector.md) has
both primary and secondary modes of motion, this parameter indicates
whether the user is pressing the modifier input defined through
[KeyboardModeSwitchKeyCode](DragDetector.md),
[GamepadModeSwitchKeyCode](DragDetector.md),
or [VRSwitchKeyCode](DragDetector.md).


**Security:** None

**Capabilities:** ["Physics", "Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#dragdetector) — 32 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
