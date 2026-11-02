---
title: UIDragDetector — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIDragDetector.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIDragDetector

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Instance which facilitates and encourages interaction with UI elements in an
experience.


The [UIDragDetector](UIDragDetector.md) instance facilitates and encourages interaction
with 2D user interface elements in an experience, such as sliders and
spinners. Key features include:

- Place a [UIDragDetector](UIDragDetector.md) under any [GuiObject](GuiObject.md) instance to make
  it draggable via all inputs without a single line of code.

- Choose from several [DragStyle](UIDragDetector.md) options,
  define how the object responds to motion via
  [ResponseStyle](UIDragDetector.md), and optionally apply
  axis, movement limits, or drag boundaries.

- Scripts can respond to manipulation of dragged objects to drive logic
  responses, such as adjusting settings.

- [UIDragDetectors](UIDragDetector.md) work in Studio as long as you're
  **not** using the **Select**, **Move**, **Scale**, or **Rotate** tools, nor
  certain plugins or Studio's **UI** editor tools.


**Inherits:** [UIComponent](UIComponent.md)

**Memory Category:** Instances

## Properties

### UIDragDetector.ActivatedCursorIcon

Sets the cursor icon to display when the mouse is activated over the
parent of this [UIDragDetector](UIDragDetector.md).


Sets the cursor icon to display when the mouse is activated over the
parent of this [UIDragDetector](UIDragDetector.md). If this property is left blank, the
detector will use the default icon.

To change the activated cursor icon, set this property to the asset ID of
the image you'd like to use.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.ActivatedCursorIconContent

Sets the cursor icon to display when the mouse is activated over the
parent of this [UIDragDetector](UIDragDetector.md). Only supports asset URIs


Sets the cursor icon to display when the mouse is activated over the
parent of this [UIDragDetector](UIDragDetector.md). If this property is left blank, the
detector will use the default icon.

To change the activated cursor icon, set this property to the asset ID of
the image you'd like to use. Only asset URIs are supported for this
property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.BoundingBehavior

Determines bounding behavior of the dragged UI object when the detector's
[BoundingUI](UIDragDetector.md) is set.


Determines bounding behavior of the dragged UI object when the detector's
[BoundingUI](UIDragDetector.md) is set. See
[UIDragDetectorBoundingBehavior](../enums/UIDragDetectorBoundingBehavior.md) for details on each setting's
behavior.


**Type:** UIDragDetectorBoundingBehavior

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.BoundingUI

Instance whose bounding area defines the drag boundaries for the parent
[GuiObject](GuiObject.md).


When set, the [UIDragDetector](UIDragDetector.md) instance will not allow the bounds of
the parent [GuiObject](GuiObject.md) to be dragged outside the bounds of the
**BoundingUI** instance.

Note that if a portion of the parent [GuiObject](GuiObject.md) is outside the
**BoundingUI** bounds, the initial input position at drag start and its
relative position during drag will be used for bounding detection until
the entirety of the dragged object is within the bounds, after which the
object will be constrained inside the bounds.


**Type:** GuiBase2d

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.CursorIcon

Sets the cursor icon to display when the mouse is hovered over the parent
of this [UIDragDetector](UIDragDetector.md).


Sets the cursor icon to display when the mouse is hovered over the parent
of this [UIDragDetector](UIDragDetector.md). If this property is left blank, the
detector will use the default icon.

To change the cursor icon, set this property to the asset ID of the image
you'd like to use.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.CursorIconContent

Sets the cursor icon to display when the mouse is hovered over the parent
of this [UIDragDetector](UIDragDetector.md). Only asset URIs are supported.


Sets the cursor icon to display when the mouse is hovered over the parent
of this [UIDragDetector](UIDragDetector.md). If this property is left blank, the
detector will use the default icon.

To change the cursor icon, set this property to the asset ID of the image
you'd like to use. Only asset URIs are supported for this property.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.DragAxis

The drag axis for the [UIDragDetector](UIDragDetector.md) instance when
[DragStyle](UIDragDetector.md) is set to
[UIDragDetectorDragStyle.TranslateLine](../enums/UIDragDetectorDragStyle.md).


[Vector2](../datatypes/Vector2.md) value that defines the axis of movement for the dragged
object when [DragStyle](UIDragDetector.md) is set to
[UIDragDetectorDragStyle.TranslateLine](../enums/UIDragDetectorDragStyle.md). The axis is defined in the
local space of the [UIDragDetector](UIDragDetector.md) unless
[ReferenceUIInstance](UIDragDetector.md) is defined,
in which case the axis is defined in that instance's local space.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Directions

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.DragRelativity

Sets the paradigm which defines the relativity of inputs/outputs from a
custom drag function.


Only applies if a custom drag function is registered through
[SetDragStyleFunction()](UIDragDetector.md) or
[AddConstraintFunction()](UIDragDetector.md).
Sets the paradigm which defines the relativity of the registered
function's inputs/outputs.

For example, returning a [UDim2.fromOffset(1, 0)](../datatypes/UDim2.md) from a
registered function with this property set to
[UIDragDetectorDragRelativity.Absolute](../enums/UIDragDetectorDragRelativity.md) will move the detector's
parent **to** `(1, 0)` in the designated
[DragSpace](UIDragDetector.md), while returning the same
[UDim2](../datatypes/UDim2.md) with this property set to
[UIDragDetectorDragRelativity.Relative](../enums/UIDragDetectorDragRelativity.md) will move the detector's
parent **by** `(1, 0)` in the designated
[DragSpace](UIDragDetector.md).


**Type:** UIDragDetectorDragRelativity

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.DragRotation

The rotation performed by the current drag.


The rotation performed by the current drag. This value is defined in
degrees relative to the local space of the [UIDragDetector](UIDragDetector.md) unless
[ReferenceUIInstance](UIDragDetector.md) is defined,
in which case the rotation is defined in the local space of that instance
and from its positive **X** axis.

This property can be changed while there is no active drag to rotate the
dragged object.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Dragged Amount

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.DragSpace

Sets the paradigm which defines the space of inputs/outputs from a custom
drag function.


Only applies if a custom drag function is registered through
[SetDragStyleFunction()](UIDragDetector.md) or
[AddConstraintFunction()](UIDragDetector.md).
Sets the paradigm which defines the space of the registered function's
inputs/outputs.

For example, if the detector's parent [GuiObject](GuiObject.md) is a child of a
parent [GuiObject](GuiObject.md) that's rotated:

- Returning a [UDim2.fromOffset(1, 0)](../datatypes/UDim2.md) from a registered function
  with this property set to [UIDragDetectorDragSpace.Parent](../enums/UIDragDetectorDragSpace.md) will
  move the detector's parent [GuiObject](GuiObject.md) to the right by 1 pixel in
  the local space affected by its parent's rotation.

- Returning a [UDim2.fromOffset(1, 0)](../datatypes/UDim2.md) from a registered function
  with this property set to [UIDragDetectorDragSpace.LayerCollector](../enums/UIDragDetectorDragSpace.md)
  will move the detector's parent [GuiObject](GuiObject.md) to the right by 1
  pixel in the space of the [LayerCollector](LayerCollector.md).


**Type:** UIDragDetectorDragSpace

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.DragStyle

The paradigm used to generate proposed motion.


The paradigm used to generate proposed motion, given a stream of input
position vectors. See [UIDragDetectorDragStyle](../enums/UIDragDetectorDragStyle.md) for options.


**Type:** UIDragDetectorDragStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.DragUDim2

The translation performed by the current drag expressed in a
[UDim2](../datatypes/UDim2.md) value.


The translation performed by the current drag expressed in a
[UDim2](../datatypes/UDim2.md) value. Translation is done through
[Offset](../datatypes/UDim.md) or [Scale](../datatypes/UDim.md) value changes
depending on the [DragRelativity](UIDragDetector.md)
value, and it is relative to the detector's local space unless a
[ReferenceUIInstance](UIDragDetector.md) is defined.

This property can be changed while there is no active drag to move the
dragged object.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Dragged Amount

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.Enabled

Whether the [UIDragDetector](UIDragDetector.md) responds to user input.


If `true`, the [UIDragDetector](UIDragDetector.md) responds to user input; if `false`,
it does not.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.MaxDragAngle

Along with [MinDragAngle](UIDragDetector.md), impedes the
detector's attempts to generate rotational motion.


If this property is greater than
[MinDragAngle](UIDragDetector.md), rotation will be clamped
within the range of [MinDragAngle](UIDragDetector.md) and
[MaxDragAngle](UIDragDetector.md). Positive values impede
clockwise rotation while negative values impede counterclockwise rotation.

This is not a constraint; it merely impedes the detector's attempts to
generate motion in order to remain within limits. See
[AddConstraintFunction()](UIDragDetector.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](UIDragDetector.md) is
[UIDragDetectorDragStyle.Rotate](../enums/UIDragDetectorDragStyle.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.MaxDragTranslation

Along with [MinDragTranslation](UIDragDetector.md),
impedes the detector's attempts to generate linear/planar motion.


If the corresponding [Offset](../datatypes/UDim.md) and/or
[Scale](../datatypes/UDim.md) values are greater than those of
[MinDragTranslation](UIDragDetector.md) in all
dimensions, linear/planar translation will be clamped within the range of
[MinDragTranslation](UIDragDetector.md) and
[MaxDragTranslation](UIDragDetector.md).

This is not a constraint; it merely impedes the detector's attempts to
generate motion in order to remain within limits. See
[AddConstraintFunction()](UIDragDetector.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](UIDragDetector.md) is
[UIDragDetectorDragStyle.TranslateLine](../enums/UIDragDetectorDragStyle.md) or
[UIDragDetectorDragStyle.TranslatePlane](../enums/UIDragDetectorDragStyle.md).


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.MinDragAngle

Along with [MaxDragAngle](UIDragDetector.md), impedes the
detector's attempts to generate rotational motion.


If this property is less than
[MaxDragAngle](UIDragDetector.md), rotation will be clamped
within the range of [MinDragAngle](UIDragDetector.md) and
[MaxDragAngle](UIDragDetector.md). Positive values impede
clockwise rotation while negative values impede counterclockwise rotation.

This is not a constraint; it merely impedes the detector's attempts to
generate motion in order to remain within limits. See
[AddConstraintFunction()](UIDragDetector.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](UIDragDetector.md) is
[UIDragDetectorDragStyle.Rotate](../enums/UIDragDetectorDragStyle.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.MinDragTranslation

Along with [MaxDragTranslation](UIDragDetector.md),
impedes the detector's attempts to generate linear/planar motion.


If the corresponding [Offset](../datatypes/UDim.md) and/or
[Scale](../datatypes/UDim.md) values are less than those of
[MaxDragTranslation](UIDragDetector.md) in all
dimensions, linear/planar translation will be clamped within the range of
[MinDragTranslation](UIDragDetector.md) and
[MaxDragTranslation](UIDragDetector.md).

This is not a constraint; it merely impedes the detector's attempts to
generate motion in order to remain within limits. See
[AddConstraintFunction()](UIDragDetector.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](UIDragDetector.md) is
[UIDragDetectorDragStyle.TranslateLine](../enums/UIDragDetectorDragStyle.md) or
[UIDragDetectorDragStyle.TranslatePlane](../enums/UIDragDetectorDragStyle.md).


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Drag Limits

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.ReferenceUIInstance

A [GuiObject](GuiObject.md) instance whose local space and absolute center
position is the reference space and origin for the detector.


A [GuiObject](GuiObject.md) instance whose local space and absolute center
position is the reference space and origin for the detector. Setting this
reference affects properties such as
[DragUDim2](UIDragDetector.md),
[DragRotation](UIDragDetector.md), and the behavior of
[DragAxis](UIDragDetector.md).


**Type:** GuiObject

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.ResponseStyle

The paradigm used to define the response to proposed motion.


Once the proposed motion has been computed and potentially constrained,
this paradigm is used to deterimine how to move (or not move) the
[GuiObject](GuiObject.md) affected by the [UIDragDetector](UIDragDetector.md). See
[UIDragDetectorResponseStyle](../enums/UIDragDetectorResponseStyle.md) for options.


**Type:** UIDragDetectorResponseStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.SelectionModeDragSpeed

Maximum drag speed for translation.


Defines the maximum drag speed for translation as a combination of
[Scale](../datatypes/UDim.md) and [Offset](../datatypes/UDim.md) of the first
ancestor [ScreenGui](ScreenGui.md) or [SurfaceGui](SurfaceGui.md) the
[UIDragDetector](UIDragDetector.md) belongs to. This value must be positive and any
value below `0` will be clamped to `0`.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.SelectionModeRotateSpeed

Maximum angle per second the [UIDragDetector](UIDragDetector.md) can rotate at.


Defines the maximum angle per second at which the [UIDragDetector](UIDragDetector.md)
can rotate. This value must be positive and any value below `0` will be
clamped to `0`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIDragDetector.UIDragSpeedAxisMapping

[UIDragSpeedAxisMapping](../enums/UIDragSpeedAxisMapping.md) value that determines the **X**/**Y**
dimension dragging speeds.


[UIDragSpeedAxisMapping](../enums/UIDragSpeedAxisMapping.md) value that determines the **X**/**Y**
dimension dragging speeds.


**Type:** UIDragSpeedAxisMapping

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### UIDragDetector:AddConstraintFunction

Adds a function to modify or constrain proposed motion.


Adds a function to modify or constrain proposed motion. The function takes
an input [UDim2](../datatypes/UDim2.md) (position) and float (rotation) of **proposed**
motion and returns a [UDim2](../datatypes/UDim2.md) and float of **modified** or
unmodified motion. You can add multiple functions which will be called in
order by `priority`, passing the results along in a chain.

The input is expressed in the space defined by the
[DragSpace](UIDragDetector.md) property, either as a delta or
the final desired position/rotation based on the
[DragRelativity](UIDragDetector.md) property. The output
should be expressed in the same space and relativity, unless overridden by
returning a specified [UIDragDetectorDragRelativity](../enums/UIDragDetectorDragRelativity.md) and
[UIDragDetectorDragSpace](../enums/UIDragDetectorDragSpace.md) as the third and fourth return values.

To remove an added constraint function, call
[Disconnect()](../datatypes/RBXScriptConnection.md) on the returned
connection object.


**Parameters**

- priority (`int`): The order of priority for functions added via this method. Higher
values take precedence over lower values.


- function (`Function`): Function for modifying or constraining proposed motion. This function
takes in input [UDim2](../datatypes/UDim2.md) and float of **proposed** motion and
returns a [UDim2](../datatypes/UDim2.md) and float of **modified** or unmodified
motion. It can optionally return an
[UIDragDetectorDragRelativity](../enums/UIDragDetectorDragRelativity.md) and [UIDragDetectorDragSpace](../enums/UIDragDetectorDragSpace.md)
as the third and fourth return values as output overrides.


**Returns**

- result (`RBXScriptConnection`): Use this connection object to remove the constraint function.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### UIDragDetector:GetReferencePosition

Returns the reference [UDim2](../datatypes/UDim2.md) position of the current drag's
reference origin.


When no [ReferenceUIInstance](UIDragDetector.md) is
set, this function returns the [UDim2](../datatypes/UDim2.md) position of the dragged
object's immediate parent [GuiObject](GuiObject.md) (if one exists), or else the
[UDim2](../datatypes/UDim2.md) position of the dragged object.

When a [ReferenceUIInstance](UIDragDetector.md) is
set, this function returns the [UDim2](../datatypes/UDim2.md) position of that reference
instance.


**Returns**

- result (`UDim2`): [UDim2](../datatypes/UDim2.md) position of the current drag's reference element.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### UIDragDetector:GetReferenceRotation

Returns the reference rotation of the current drag's reference element.


When no [ReferenceUIInstance](UIDragDetector.md) is
set, this function returns the rotation of the dragged object's immediate
parent [GuiObject](GuiObject.md) (if one exists), or else the rotation of the
dragged object.

When a [ReferenceUIInstance](UIDragDetector.md) is
set, this function returns the rotation of that reference instance.


**Returns**

- result (`float`): Rotation of the current drag's reference element.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### UIDragDetector:SetDragStyleFunction

Passes a function to be used if and only if
[DragStyle](UIDragDetector.md) is set to
[UIDragDetectorDragStyle.Scriptable](../enums/UIDragDetectorDragStyle.md).


Passes a function to be used if and only if
[DragStyle](UIDragDetector.md) is set to
[UIDragDetectorDragStyle.Scriptable](../enums/UIDragDetectorDragStyle.md). The given function receives the
signal's screen space input position with type [Vector2](../datatypes/Vector2.md), and it
returns a [UDim2](../datatypes/UDim2.md) (position) and float (rotation) containing the
desired motion of the drag. The space of the return values and the
relativity of the motion are determined by the
[DragSpace](UIDragDetector.md) and
[DragRelativity](UIDragDetector.md) properties, unless
overridden by returning a specified [UIDragDetectorDragRelativity](../enums/UIDragDetectorDragRelativity.md)
and [UIDragDetectorDragSpace](../enums/UIDragDetectorDragSpace.md) as the third and fourth return values.

If the function returns `nil`, the object will not be moved. This is
useful if the script has not yet collected all the information it needs to
give the correct answer, or in temporary cases where you want the object
to stay where it is.


**Parameters**

- function (`Function`): Function for monitoring
[DragContinue](UIDragDetector.md) signals. This
function receives the signal's screen space input position and returns
a [UDim2](../datatypes/UDim2.md) and float containing the desired motion of the drag
in the desired space and relativity. If this function returns `nil`,
the object will not be moved.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### UIDragDetector.DragContinue

Fires when a user continues dragging the UI element after
[DragStart](UIDragDetector.md) has been initiated.


Fires when a user continues dragging the UI element after
[DragStart](UIDragDetector.md) has been initiated.


**Parameters**

- inputPosition (`Vector2`): [Vector2](../datatypes/Vector2.md) representing the current input position.


**Security:** None

**Capabilities:** ["UI"]

### UIDragDetector.DragEnd

Fires when a user stops dragging the UI element.


Fires when a user stops dragging the UI element.


**Parameters**

- inputPosition (`Vector2`): [Vector2](../datatypes/Vector2.md) representing the current input position.


**Security:** None

**Capabilities:** ["UI"]

### UIDragDetector.DragStart

Fires when a user starts dragging the UI element.


Fires when a user starts dragging the UI element.


**Parameters**

- inputPosition (`Vector2`): [Vector2](../datatypes/Vector2.md) representing the current input position.


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uidragdetector) — 25 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
