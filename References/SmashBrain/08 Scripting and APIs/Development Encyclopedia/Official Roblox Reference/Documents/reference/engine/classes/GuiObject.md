---
title: GuiObject — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GuiObject.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GuiObject

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class for all 2D user interface objects.


[GuiObject](GuiObject.md) is an abstract class (much like [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29) for a 2D
user interface object. It defines all the properties relating to the display
of a graphical user interface (GUI) object such as [Size](GuiObject.md)
and [Position](GuiObject.md). It also has some useful read‑only
properties like [AbsolutePosition](GuiObject.md),
[AbsoluteSize](GuiObject.md), and
[AbsoluteRotation](GuiObject.md).

To manipulate the layout of GUI objects in special ways, you can use a layout
structure such as [list/flex](../../../ui/list-flex-layouts.md) or
[grid](../../../ui/grid-table-layouts.md), and you can style them beyond their
core properties through
[appearance modifiers](../../../ui/appearance-modifiers.md).

Although it's possible to detect mouse button events on any GUI object using
[InputBegan](GuiObject.md) and
[InputEnded](GuiObject.md), only [ImageButton](ImageButton.md) and
[TextButton](TextButton.md) have convenient dedicated events such as
[Activated](TextButton.md) to detect click/press.


**Inherits:** [GuiBase2d](GuiBase2d.md)

**Descendants:** [CanvasGroup](CanvasGroup.md), [Frame](Frame.md), [GuiButton](GuiButton.md), [GuiLabel](GuiLabel.md), [InputActionLabel](InputActionLabel.md), [ScrollingFrame](ScrollingFrame.md), [TextBox](TextBox.md), [TextChannelWindow](TextChannelWindow.md), [VideoDisplay](VideoDisplay.md), [VideoFrame](VideoFrame.md), [ViewportFrame](ViewportFrame.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Gui

## Properties

### GuiObject.Active

Determines whether this UI element sinks input.


This property determines whether the [GuiObject](GuiObject.md) will sink input to
3D space, such as underlying models with a [ClickDetector](ClickDetector.md) class
like [DragDetector](DragDetector.md).

For [GuiButton](GuiButton.md) objects ([ImageButton](ImageButton.md) and
[TextButton](https://create.roblox.com/docs/reference/engine/classes/TextButton.md%29), this property determines whether
[Activated](GuiButton.md) fires
([AutoButtonColor](GuiButton.md) will still work for
those as well). The events [InputBegan](GuiObject.md),
[InputChanged](GuiObject.md), and
[InputEnded](GuiObject.md) work as normal no matter the value
of this property.


**Code Samples:** ["TextButton-Active-Debounce"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.AnchorPoint

Determines the origin point of a [GuiObject](GuiObject.md), relative to its
absolute size.


This property determines the origin point of a [GuiObject](GuiObject.md), relative
to its absolute size. The origin point determines from where the element
is positioned (through [GuiObject.Position](https://create.roblox.com/docs/reference/engine/classes/GuiObject.md%29) and from which the
rendered [GuiObject.Size](GuiObject.md) expands.

See [here](../../../ui/position-and-size.md#anchorpoint) for illustrated
diagrams and details.


**Code Samples:** ["AnchorPoint-Demo"]

**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.AutomaticSize

Determines whether resizing occurs based on child content.


This property is used to automatically size parent UI objects based on the
size of its descendants. You can use this property to dynamically add text
and other content to a UI object at edit or run time, and the size will
adjust to fit that content.

When [AutomaticSize](GuiObject.md) is set to an
[AutomaticSize](../enums/AutomaticSize.md) value to anything other than
[None](../enums/AutomaticSize.md), this UI object may resize depending on its
child content.

For more information on how to use this property and how it works, please
see [here](../../../ui/size-modifiers.md#automatic-sizing).


**Code Samples:** ["automaticsize-uilistlayout"]

**Type:** AutomaticSize

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.BackgroundColor

Determines the color of the [GuiObject](GuiObject.md) background.


Determines the color of the [GuiObject](GuiObject.md) background.


**Type:** BrickColor

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated in favor of the `Datatype.Color3` property
`Class.GuiObject.BackgroundColor3`, which should be used in new work
instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### GuiObject.BackgroundColor3

Determines the [GuiObject](GuiObject.md) background color.


This property determines the color of a [GuiObject](GuiObject.md) background (the
fill color). If your element contains text, such as a [TextBox](TextBox.md),
[TextButton](TextButton.md), or [TextLabel](TextLabel.md), make sure the color of your
background contrasts the text's color.

Another property that determines the visual properties of the background
is [GuiObject.BackgroundTransparency](GuiObject.md); if this is set to `1`,
neither the background nor the border will render.

See also [BorderColor3](GuiObject.md).


**Code Samples:** ["Rainbow-Frame"]

**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.BackgroundTransparency

Determines the transparency of the [GuiObject](GuiObject.md) background and
border.


This property determines the transparency of the [GuiObject](GuiObject.md)
background and border. It does not, however, determine the transparency of
text if the GUI is a [TextBox](TextBox.md), [TextButton](TextButton.md), or
[TextLabel](TextLabel.md); text transparency is determined
[TextBox.TextTransparency](TextBox.md), [TextButton.TextTransparency](TextButton.md), and
[TextLabel.TextTransparency](TextLabel.md) respectively.

If this property is set to `1`, neither the background nor the border will
render and the GUI background will be completely transparent.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.BorderColor

Determines the color of the [GuiObject](GuiObject.md) border.


Determines the color of the [GuiObject](GuiObject.md) border.


**Type:** BrickColor

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated in favor of the `Datatype.Color3` property
BorderColor3, which should be used in new work instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### GuiObject.BorderColor3

Determines the color of the [GuiObject](GuiObject.md) border.


Determines the color of the [GuiObject](GuiObject.md) rectangular border (also
known as the stroke color). This is separate from the object's
[GuiObject.BackgroundColor3](GuiObject.md). You will not be able to see the
object's border if its [GuiObject.BorderSizePixel](GuiObject.md) property is set
to `0`.

Note that the [UIStroke](UIStroke.md) component allows for more advanced border
effects.


**Code Samples:** ["Button-Highlight"]

**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.BorderMode

Determines in what manner the [GuiObject](GuiObject.md) border is laid out
relative to its dimensions.


This property determines in what manner the [GuiObject](GuiObject.md) border is
laid out relative to its dimensions using the enum of the same name,
[BorderMode](../enums/BorderMode.md).

Note that [UIStroke](UIStroke.md) can override this property and allow for more
advanced border effects.


**Type:** BorderMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.BorderSizePixel

Determines the pixel width of the [GuiObject](GuiObject.md) border.


This property determines how wide the [GuiObject](GuiObject.md) border renders, in
pixels. Setting this to 0 disables the border altogether.

Note that [UIStroke](UIStroke.md) can override this property and allow for more
advanced border effects.


**Code Samples:** ["Button-Highlight"]

**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.ClipsDescendants

Determines if descendant [GuiObjects](GuiObject.md) outside of the
bounds of a parent GUI element should render.


This property determines if the [GuiObject](GuiObject.md) will clip (make
invisible) any portion of descendant GUI elements that would otherwise
render outside the bounds of the rectangle.

#### Rotation Behavior

When [StarterGui.ClipsDescendantsSupportsRotation](StarterGui.md) is enabled,
clipping works correctly for rotated shapes. However, clipping **by**
rotated shapes (when the clipping parent itself is rotated) or by rounded
corners ([UICorner](https://create.roblox.com/docs/reference/engine/classes/UICorner.md%29) is not supported.

When [StarterGui.ClipsDescendantsSupportsRotation](StarterGui.md) is **not**
enabled and this [GuiObject](GuiObject.md) or any ancestor [GuiObject](GuiObject.md) has a
**non‑zero** [Rotation](GuiObject.md), this property is
**ignored** and descendant GUI elements will render regardless of this
property's value.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.Draggable

Determines whether a [GuiObject](GuiObject.md) (and its descendants) can be
dragged around the screen.


This indicates whether a [GuiObject](GuiObject.md) (and its descendants) can be
dragged around the screen.


**Type:** boolean

**Tags:** ["Deprecated"]

**Deprecation Message:** This property is deprecated. Use `Class.UIDragDetector` instead, as it
supports more input types and can be better customized.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.GuiState

Determines whether the player's mouse is being actively pressed on the
[GuiObject](GuiObject.md) or not.


When the player's finger is being tapped and held on the
[GuiObject](GuiObject.md), the [GuiState](GuiObject.md) of the
[GuiObject](GuiObject.md) will be set to [Press](../enums/GuiState.md). Similarly,
When the player's finger is being released from the [GuiObject](GuiObject.md), the
[GuiState](GuiObject.md) of the [GuiObject](GuiObject.md) will be set
to [Idle](../enums/GuiState.md), and when
[Interactable](GuiObject.md) is turned off on the
[GuiObject](GuiObject.md), the `GuiState` of the [GuiObject](GuiObject.md) will be
set to [NonInteractable](../enums/GuiState.md).


**Type:** GuiState

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.InputSink

Controls whether, and how, the [GuiObject](GuiObject.md) sinks input that occurs
over it.


Controls whether, and to what degree, the [GuiObject](GuiObject.md) sinks input
that occurs over it, using [InputSink](../enums/InputSink.md). Sinking input prevents it
from passing through to objects behind the element, including 3D objects
in the world such as those with a [ClickDetector](ClickDetector.md) or
[DragDetector](DragDetector.md). It defaults to [InputSink.None](../enums/InputSink.md), except on
[GuiButton](GuiButton.md) objects ([ImageButton](ImageButton.md) and [TextButton](https://create.roblox.com/docs/reference/engine/classes/TextButton.md%29),
where it defaults to [InputSink.Activate](../enums/InputSink.md).

- [InputSink.None](../enums/InputSink.md) — the object does not sink input on its own.
- [InputSink.Activate](../enums/InputSink.md) — the object sinks the mouse-button and touch
  press/release input used to activate it, but lets other input (such as
  mouse movement) pass through.
- [InputSink.All](../enums/InputSink.md) — the object sinks all input that occurs over it.

This property is a more granular successor to the boolean
[Active](GuiObject.md) property, which can only sink all input or
none. The [InputBegan](GuiObject.md),
[InputChanged](GuiObject.md), and
[InputEnded](GuiObject.md) events fire regardless of this
property's value.


**Type:** InputSink

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### GuiObject.Interactable

Determines whether the [GuiButton](GuiButton.md) can be interacted with or not, or
if the [GuiState](../enums/GuiState.md) of the [GuiObject](GuiObject.md) is changing or
not.


Determines whether the [GuiButton](GuiButton.md) can be interacted with or not, or
if the [GuiState](../enums/GuiState.md) of the [GuiObject](GuiObject.md) is changing or
not.

On a [GuiButton](GuiButton.md):

- When the [Interactable](GuiObject.md) setting on the
  [GuiButton](GuiButton.md) is set to `false`, the [GuiButton](GuiButton.md) will no
  longer be able to be pressed or clicked, and the
  [GuiState](GuiObject.md) will be constantly set to
  [NonInteractable](../enums/GuiState.md).
- When the [Interactable](GuiObject.md) setting on the
  [GuiButton](GuiButton.md) is set to `true`, the [GuiButton](GuiButton.md) will behave
  normally again and the [GuiState](GuiObject.md) will behave
  normally.

On a [GuiObject](GuiObject.md):

- When the [Interactable](GuiObject.md) setting on the
  [GuiButton](GuiButton.md) is set to `false`, the
  [GuiState](GuiObject.md) will be constantly set to
  [NonInteractable](../enums/GuiState.md).
- When the [Interactable](GuiObject.md) setting on the
  [GuiButton](GuiButton.md) is set to `true`, the
  [GuiState](GuiObject.md) will behave normally again.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.LayoutOrder

Controls the sort order of the [GuiObject](GuiObject.md) when used with a
[UIGridStyleLayout](UIGridStyleLayout.md).


This property controls the sorting order of the [GuiObject](GuiObject.md) when
using a [UIGridStyleLayout](UIGridStyleLayout.md) (such as [UIListLayout](UIListLayout.md) or
[UIPageLayout](https://create.roblox.com/docs/reference/engine/classes/UIPageLayout.md%29) with [SortOrder](UIGridStyleLayout.md)
set to [SortOrder.LayoutOrder](../enums/SortOrder.md). It has no functionality if the object
does not have a sibling UI layout structure.

[GuiObjects](GuiObject.md) are sorted in ascending order where lower
values take priority over higher values. Objects with equal values fall
back to the order they were added in.

If you are unsure if you'll need to add an element between two existing
elements in the future, it's a good practice to use multiples of `100`
(`0`, `100`, `200`, etc.). This ensures a large gap of layout order values
which you can use for elements ordered in-between other elements.

See also [ZIndex](GuiObject.md) which determines the object's
**rendering** order instead of sorting order.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.NextSelectionDown

Sets the [GuiObject](GuiObject.md) which will be selected when the gamepad
selector is moved downward.


This property sets the [GuiObject](GuiObject.md) selected when the user moves the
[gamepad](../../../input/gamepad.md) selector downward. If this property
is empty, moving the gamepad downward will not change the selected GUI.

Moving the gamepad selector downward sets the
[GuiService.SelectedObject](GuiService.md) to this object unless the GUI is not
[Selectable](GuiObject.md). Note that this property can be
set to a GUI element even if it is not
[Selectable](GuiObject.md), so you should ensure that the
value of a GUI's selectable property matches your expected behavior.

See also [NextSelectionUp](GuiObject.md),
[NextSelectionLeft](GuiObject.md), and
[NextSelectionRight](GuiObject.md).


**Code Samples:** ["creating-a-gamepad-selection-grid"]

**Type:** GuiObject

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.NextSelectionLeft

Sets the [GuiObject](GuiObject.md) which will be selected when the gamepad
selector is moved to the left.


This property sets the [GuiObject](GuiObject.md) selected when the user moves the
[gamepad](../../../input/gamepad.md) selector to the left. If this
property is empty, moving the gamepad to the left will not change the
selected GUI.

Moving the gamepad selector to the left sets the
[GuiService.SelectedObject](GuiService.md) to this object unless the GUI is not
[Selectable](GuiObject.md). Note that this property can be
set to a GUI element even if it is not
[Selectable](GuiObject.md), so you should ensure that the
value of a GUI's selectable property matches your expected behavior.

See also [NextSelectionUp](GuiObject.md),
[NextSelectionDown](GuiObject.md), and
[NextSelectionRight](GuiObject.md).


**Code Samples:** ["creating-a-gamepad-selection-grid"]

**Type:** GuiObject

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.NextSelectionRight

Sets the [GuiObject](GuiObject.md) which will be selected when the gamepad
selector is moved to the right.


This property sets the [GuiObject](GuiObject.md) selected when the user moves the
[gamepad](../../../input/gamepad.md) selector to the right. If this
property is empty, moving the gamepad to the right will not change the
selected GUI.

Moving the gamepad selector to the right sets the
[GuiService.SelectedObject](GuiService.md) to this object unless the GUI is not
[Selectable](GuiObject.md). Note that this property can be
set to a GUI element even if it is not
[Selectable](GuiObject.md), so you should ensure that the
value of a GUI's selectable property matches your expected behavior.

See also [NextSelectionUp](GuiObject.md),
[NextSelectionDown](GuiObject.md), and
[NextSelectionLeft](GuiObject.md).


**Code Samples:** ["creating-a-gamepad-selection-grid"]

**Type:** GuiObject

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.NextSelectionUp

Sets the [GuiObject](GuiObject.md) which will be selected when the gamepad
selector is moved upward.


This property sets the [GuiObject](GuiObject.md) selected when the user moves the
[gamepad](../../../input/gamepad.md) selector upward. If this property is
empty, moving the gamepad upward will not change the selected GUI.

Moving the gamepad selector upward sets the
[GuiService.SelectedObject](GuiService.md) to this object unless the GUI is not
[Selectable](GuiObject.md). Note that this property can be
set to a GUI element even if it is not
[Selectable](GuiObject.md), so you should ensure that the
value of a GUI's selectable property matches your expected behavior.

See also [NextSelectionDown](GuiObject.md),
[NextSelectionLeft](GuiObject.md),
[NextSelectionRight](GuiObject.md).


**Code Samples:** ["creating-a-gamepad-selection-grid"]

**Type:** GuiObject

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.Position

Determines the pixel and scalar position of the [GuiObject](GuiObject.md).


This property determines the [GuiObject](GuiObject.md) pixel and scalar position
using a [UDim2](../datatypes/UDim2.md). Position is centered around the object's
[GuiObject.AnchorPoint](GuiObject.md).

The scalar position is relative to the size of the parent GUI element, if
any.

The pixel portions of the [UDim2](../datatypes/UDim2.md) value are the same regardless
of the parent GUI's size. The values represent the position of the object
in pixels. An object's actual pixel position can be read from the
[GuiBase2d.AbsolutePosition](GuiBase2d.md) property.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.Rotation

Determines the number of degrees by which the [GuiObject](GuiObject.md) is
rotated.


This property determines the number of degrees by which the
[GuiObject](GuiObject.md) is rotated. Rotation is relative to the **center** of
the object, **not** the [AnchorPoint](GuiObject.md), meaning
you cannot change the point of rotation. Additionally, this property is
not compatible with [ClipsDescendants](GuiObject.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.Selectable

Determine whether the [GuiObject](GuiObject.md) can be selected by a gamepad.


This property determines whether the [GuiObject](GuiObject.md) can be selected
when navigating GUIs using a gamepad.

If this property is `true`, a GUI can be selected. Selecting a GUI also
sets the [GuiService.SelectedObject](GuiService.md) property to that object.

When this is `false`, the GUI cannot be selected. However, setting this to
`false` when a GUI is selected will not deselect it nor change the value
of the [GuiService.SelectedObject](GuiService.md) property.

Add [GuiObject.SelectionGained](GuiObject.md) and [GuiObject.SelectionLost](GuiObject.md)
will not fire for the element. To deselect a GuiObject, you must change
the [GuiService.SelectedObject](GuiService.md) property.

This property is useful if a GUI is connected to several GUIs via
properties such as this [GuiObject.NextSelectionUp](GuiObject.md),
[GuiObject.NextSelectionDown](GuiObject.md), [NextSelectionRight](GuiObject.md),
or [NextSelectionLeft](GuiObject.md). Rather than change all of the
properties so that the Gamepad cannot select the GUI, you can disable its
Selectable property to temporarily prevent it from being selected. Then,
when you want the gamepad selector to be able to select the GUI, simply
re-enable its selectable property.


**Code Samples:** ["limiting-textbox-selection"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.SelectionImageObject

Overrides the default selection adornment used for gamepads.


This property overrides the default selection adornment used for gamepads.

Note that the chosen
[SelectionImageObject](GuiObject.md) overlays the
selected [GuiObject](GuiObject.md) with the [Size](GuiObject.md) of the
image. For best results, you should size the custom `SelectionImageObject`
via the scale [UDim2](../datatypes/UDim2.md) values to help ensure that the object
scales properly over the selected element.

Changing the [SelectionImageObject](GuiObject.md)
for a [GuiObject](GuiObject.md) element only affects that element. To affect all
of a user's GUI elements, set the [PlayerGui.SelectionImageObject](PlayerGui.md)
property.

To determine or set which GUI element is selected by the user, you can use
the [GuiService.SelectedObject](GuiService.md) property. The player uses the
gamepad to select different GUI elements, invoking the
[NextSelectionUp](GuiObject.md),
[NextSelectionDown](GuiObject.md),
[NextSelectionLeft](GuiObject.md), and
[NextSelectionRight](GuiObject.md) events.


**Type:** GuiObject

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.SelectionOrder

The order of [GuiObjects](GuiObject.md) selected by the gamepad UI
selection.


GuiObjects with a lower SelectionOrder are selected earlier than
GuiObjects with a higher SelectionOrder when starting the gamepad
selection or calling [GuiService:Select()](GuiService.md) on an ancestor. This
property does not affect directional navigation. Default value is 0.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Selection

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.Size

Determines the pixel and scalar size of the [GuiObject](GuiObject.md).


This property determines the [GuiObject](GuiObject.md) scalar and pixel size using
a [UDim2](../datatypes/UDim2.md).

The scalar size is relative to the size of the parent GUI element, if any.

The pixel portions of the [UDim2](../datatypes/UDim2.md) value are the same regardless
of the parent GUI's size. The values represent the size of the object in
pixels. An object's actual pixel size can be read from the
[GuiBase2d.AbsoluteSize](GuiBase2d.md) property.

If the [GuiObject](GuiObject.md) has a parent, its size along each axis is also
influenced by the parent's
[SizeConstraint](GuiObject.md).


**Code Samples:** ["Health-Bar"]

**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.SizeConstraint

Sets the [Size](GuiObject.md) axes that the [GuiObject](GuiObject.md) will
be based on, relative to the size of its parent.


This property sets the [Size](GuiObject.md) axes that the
[GuiObject](GuiObject.md) will be based on, relative to the size of its parent.

This property is useful for creating GUI objects that are meant to scale
with either the width **or** height of a parent object, but not both,
effectively preserving the aspect ratio of the object.


**Type:** SizeConstraint

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.Transparency

A mixed property of
[BackgroundTransparency](GuiObject.md) and
[TextTransparency](TextLabel.md).


A mixed property of
[BackgroundTransparency](GuiObject.md) and
[TextTransparency](TextLabel.md).


**Type:** float

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated and indexing it will return
`Class.GuiObject.BackgroundTransparency|BackgroundTransparency`.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### GuiObject.Visible

Determines whether the [GuiObject](GuiObject.md) and its descendants will be
rendered.


This property whether the [GuiObject](GuiObject.md) and its descendants will be
rendered.

The rendering of individual components of a [GuiObject](GuiObject.md) can be
controlled individually through transparency properties such as
[GuiObject.BackgroundTransparency](GuiObject.md),
[TextLabel.TextTransparency](TextLabel.md) and
[ImageLabel.ImageTransparency](ImageLabel.md).

When this property is `false`, the [GuiObject](GuiObject.md) will be ignored by
layout structures such as [UIListLayout](UIListLayout.md), [UIGridLayout](UIGridLayout.md), and
[UITableLayout](UITableLayout.md). In other words, the space that the element would
otherwise occupy in the layout is used by other elements instead.


**Code Samples:** ["UI-Window"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiObject.ZIndex

Determines the order in which a [GuiObject](GuiObject.md) renders relative to
others.


This property determines the order in which a [GuiObject](GuiObject.md) renders
relative to others.

By default, [GuiObjects](GuiObject.md) render in ascending priority
order where those with lower [ZIndex](GuiObject.md) values are
rendered under those with higher values. You can change the render order
within a [ScreenGui](ScreenGui.md), [SurfaceGui](SurfaceGui.md), or [BillboardGui](BillboardGui.md) by
changing the value of its
[ZIndexBehavior](LayerCollector.md).

If you are unsure if you'll need to add an element between two existing
elements in the future, it's a good practice to use multiples of `100`
(`0`, `100`, `200`, etc.). This ensures a large gap of render order values
which you can use for elements layered in-between other elements.

See also [LayoutOrder](GuiObject.md) which controls the
**sorting** order of a [GuiObject](GuiObject.md) when used with a layout structure
such as [UIListLayout](UIListLayout.md) or [UIGridLayout](UIGridLayout.md).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### GuiObject:TweenPosition

Smoothly moves a GUI to a new [UDim2](../datatypes/UDim2.md).


Smoothly moves a GUI to a new [UDim2](../datatypes/UDim2.md) position in the specified
time using the specified [EasingDirection](../enums/EasingDirection.md) and [EasingStyle](../enums/EasingStyle.md).

This function will return whether the tween will play. It will not play if
another tween is acting on the [GuiObject](GuiObject.md) and the override
parameter is `false`.

See also [GuiObject:TweenSize()](GuiObject.md) and
[GuiObject:TweenSizeAndPosition()](GuiObject.md).


**Code Samples:** ["GuiObject-TweenPosition1"]

**Parameters**

- endPosition (`UDim2`): Where the GUI should move to.


- easingDirection (`EasingDirection`): The direction in which to ease the GUI to the _endPosition_.


- easingStyle (`EasingStyle`): The style in which to ease the GUI to the _endPosition_.


- time (`float`): How long, in seconds, the tween should take to complete.


- override (`boolean`): Whether the tween will override an in-progress tween.


- callback (`Function`): A callback function to execute when the tween completes.


**Returns**

- result (`boolean`): Whether the tween will play.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated in favor of using `Class.TweenService`, which
allows for better customization using an object-oriented and event-based
approach.

- The `easingDirection`, `easingStyle`, and `time` parameters are handled
  by a `Datatype.TweenInfo`
- The `override` parameter is no longer relevant; tweens always override
  previous tweens on the same property.
- The `callback` parameter is better suited by the `Class.Tween.Completed`
  event. The `Enum.PlaybackState` enum passed by that event provides a
  more detailed description of the tween's completion state.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### GuiObject:TweenSize

Smoothly resizes a [GuiObject](GuiObject.md) to a new [UDim2](../datatypes/UDim2.md).


Smoothly resizes a [GuiObject](GuiObject.md) to a new [UDim2](../datatypes/UDim2.md) in the
specified time using the specified [EasingDirection](../enums/EasingDirection.md) and
[EasingStyle](../enums/EasingStyle.md).

This function will return whether the tween will play. Normally this will
always return `true`, but it will return `false` if another tween is
active and override is set to `false`.

See also [GuiObject:TweenSize()](GuiObject.md) and
[GuiObject:TweenSizeAndPosition()](GuiObject.md).


**Code Samples:** ["tween-a-gui-s-size"]

**Parameters**

- endSize (`UDim2`): The size that the GUI should resize.


- easingDirection (`EasingDirection`): The direction in which to ease the GUI to the _endSize_.


- easingStyle (`EasingStyle`): The style in which to ease the GUI to the _endSize_.


- time (`float`): How long, in seconds, the tween should take to complete.


- override (`boolean`): Whether the tween will override an in-progress tween.


- callback (`Function`): A callback function to execute when the tween completes.


**Returns**

- result (`boolean`): Whether the tween will play.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated in favor of using `Class.TweenService`, which
allows for better customization using an object-oriented and event-based
approach.

- The `easingDirection`, `easingStyle`, and `time` parameters are handled
  by a `Datatype.TweenInfo`
- The `override` parameter is no longer relevant; tweens always override
  previous tweens on the same property.
- The `callback` parameter is better suited by the `Class.Tween.Completed`
  event. The `Enum.PlaybackState` enum passed by that event provides a
  more detailed description of the tween's completion state.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### GuiObject:TweenSizeAndPosition

Smoothly moves a GUI to a new size and position.


Smoothly resizes and moves a GUI to a new [UDim2](../datatypes/UDim2.md) size and
position in the specified time using the specified [EasingDirection](../enums/EasingDirection.md)
and [EasingStyle](../enums/EasingStyle.md).

This function will return whether the tween will play. Normally this will
always return `true`, but it will return `false` if another tween is
active and override is set to `false`.

See also [GuiObject:TweenSize()](GuiObject.md) and
[GuiObject:TweenSizeAndPosition()](GuiObject.md).


**Code Samples:** ["GuiObject-TweenSizeAndPosition1"]

**Parameters**

- endSize (`UDim2`): The size that the GUI should resize.


- endPosition (`UDim2`): Where the GUI should move to.


- easingDirection (`EasingDirection`): The direction in which to ease the GUI to the _endSize_ and
_endPosition_.


- easingStyle (`EasingStyle`): The style in which to ease the GUI to the _endSize_ and _endPosition_.


- time (`float`): How long, in seconds, the tween should take to complete.


- override (`boolean`): Whether the tween will override an in-progress tween.


- callback (`Function`): A callback function to execute when the tween completes.


**Returns**

- result (`boolean`): Whether the tween will play.


**Tags:** ["Deprecated"]

**Deprecation Message:** This function is deprecated in favor of using `Class.TweenService`, which
allows for better customization using an object-oriented and event-based
approach.

- The `easingDirection`, `easingStyle`, and `time` parameters are handled
  by a `Datatype.TweenInfo`
- The `override` parameter is no longer relevant; tweens always override
  previous tweens on the same property.
- The `callback` parameter is better suited by the `Class.Tween.Completed`
  event. The `Enum.PlaybackState` enum passed by that event provides a
  more detailed description of the tween's completion state.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### GuiObject.DragBegin

Fired when a player begins dragging the object.


This event fires when a player begins dragging the object.

See also [GuiObject.DragStopped](GuiObject.md).


**Code Samples:** ["GuiObject-DragBegin1"]

**Parameters**

- initialPosition (`UDim2`): A [UDim2](../datatypes/UDim2.md) value of the position of the [GuiObject](GuiObject.md)
before any drag operation began.


**Tags:** ["Deprecated"]

**Deprecation Message:** This property is deprecated. Use `Class.UIDragDetector` instead, as it
supports more input types and can be better customized.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.DragStopped

Fired when a player stops dragging the object.


This event fires when a player stops dragging the object.

See also [GuiObject.DragBegin](GuiObject.md).


**Code Samples:** ["GuiObject-DragStopped1"]

**Parameters**

- x (`int`): The mouse's **X** screen location in pixels, relative to the top left
corner of the screen.


- y (`int`): The mouse's **Y** screen location in pixels, relative to the top left
corner of the screen.


**Tags:** ["Deprecated"]

**Deprecation Message:** This property is deprecated. Use `Class.UIDragDetector` instead, as it
supports more input types and can be better customized.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.InputBegan

Fired when a user begins interacting via a Human-Computer Interface device
(Mouse button down, touch begin, keyboard button down, etc).


This event fires when a user begins interacting with the [GuiObject](GuiObject.md)
via a Human-Computer Interface device (Mouse button down, touch begin,
keyboard button down, etc).

The [UserInputService](UserInputService.md) has a similarly named event that is not
restricted to a specific UI element: [UserInputService.InputBegan](UserInputService.md).

This event will always fire regardless of game state.

See also [GuiObject.InputEnded](GuiObject.md) and [GuiObject.InputChanged](GuiObject.md).


**Code Samples:** ["tracking-the-beginning-of-input-on-a-guiobject"]

**Parameters**

- input (`InputObject`): An [InputObject](InputObject.md), which contains useful data for querying user
input such as the [type of input](../enums/UserInputType.md),
[state of input](../enums/UserInputState.md), and
[screen coordinates of the input](InputObject.md).


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.InputChanged

Fired when a user changes how they're interacting via a Human-Computer
Interface device (Mouse button down, touch begin, keyboard button down,
etc).


This event fires when a user changes how they're interacting via a
Human-Computer Interface device (Mouse button down, touch begin, keyboard
button down, etc).

The [UserInputService](UserInputService.md) has a similarly named event that is not
restricted to a specific UI element:
[UserInputService.InputChanged](UserInputService.md).

This event will always fire regardless of game state.

See also [GuiObject.InputBegan](GuiObject.md) and [GuiObject.InputEnded](GuiObject.md).


**Code Samples:** ["guiobject-inputchanged-demo"]

**Parameters**

- input (`InputObject`): An [InputObject](InputObject.md), which contains useful data for querying user
input such as the [type of input](../enums/UserInputType.md),
[state of input](../enums/UserInputState.md), and
[screen coordinates of the input](InputObject.md).


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.InputEnded

Fired when a user stops interacting via a Human-Computer Interface device
(Mouse button down, touch begin, keyboard button down, etc).


The InputEnded event fires when a user stops interacting via a
Human-Computer Interface device (Mouse button down, touch begin, keyboard
button down, etc).

The [UserInputService](UserInputService.md) has a similarly named event that is not
restricted to a specific UI element: [UserInputService.InputEnded](UserInputService.md).

This event will always fire regardless of game state.

See also [GuiObject.InputBegan](GuiObject.md) and [GuiObject.InputChanged](GuiObject.md).


**Code Samples:** ["tracking-the-end-of-input-on-a-guiobject"]

**Parameters**

- input (`InputObject`): An [InputObject](InputObject.md), which contains useful data for querying user
input such as the [UserInputType](../enums/UserInputType.md), [UserInputState](../enums/UserInputState.md), and
[InputObject.Position](InputObject.md).


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.MouseEnter

Fires when a user moves their mouse into a GUI element.


The MouseEnter event fires when a user moves their mouse into a
[GuiObject](GuiObject.md) element.

Please do not rely on the `x` and `y` arguments passed by this event as a
fool-proof way to determine where the user's mouse is when it enters a
GUI. These coordinates may vary even when the mouse enters the GUI via the
same edge - particularly when the mouse enters the element quickly. This
is due to the fact the coordinates indicate the position of the mouse when
the event fires rather than the exact moment the mouse enters the GUI.

This event fires even when the GUI element renders beneath another
element.

If you would like to track when a user's mouse leaves a GUI element, you
can use the [GuiObject.MouseLeave](GuiObject.md) event.

##### See Also

- [GuiObject.MouseLeave](GuiObject.md)
- [GuiObject.MouseMoved](GuiObject.md)
- [GuiObject.MouseWheelForward](GuiObject.md)
- [GuiObject.MouseWheelBackward](GuiObject.md)


**Code Samples:** ["GuiObject-MouseEnter1"]

**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels, relative to the top
left corner of the screen.


- y (`int`): The mouse's **Y** screen coordinate in pixels, relative to the top
left corner of the screen.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.MouseLeave

Fires when a user moves their mouse out of a GUI element.


The MouseLeave event fires when a user moves their mouse out of a
[GuiObject](GuiObject.md) element.

Please do not rely on the `x` and `y` arguments passed by this event as a
fool-proof way to determine where the user's mouse is when it leaves a
GUI. These coordinates may vary even when the mouse leaves the GUI via the
same edge - particularly when the mouse leaves the element quickly. This
is due to the fact the coordinates indicate the position of the mouse when
the event fires rather than the exact moment the mouse leaves the GUI.

This event fires even when the GUI element renders beneath another
element.

##### See Also

- [GuiObject.MouseEnter](GuiObject.md)
- [GuiObject.MouseMoved](GuiObject.md)
- [GuiObject.MouseWheelForward](GuiObject.md)
- [GuiObject.MouseWheelBackward](GuiObject.md)


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels, relative to the top
left corner of the screen.


- y (`int`): The mouse's **Y** screen coordinate in pixels, relative to the top
left corner of the screen.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.MouseMoved

Fires whenever a user moves their mouse while it is inside a GUI element.


Fires whenever a user moves their mouse while it is inside a
[GuiObject](GuiObject.md) element. It is similar to [Mouse.Move](Mouse.md), which
fires regardless whether the user's mouse is over a GUI element.

Note, this event fires when the mouse's position is updated, therefore it
will fire repeatedly while being moved.

The `x` and `y` arguments indicate the updated screen coordinates of the
user's mouse in pixels. These can be useful to determine the mouse's
location on the GUI, screen, and delta since the mouse's previous position
if it is being tracked in a global variable.

The code below demonstrates how to determine the [Vector2](../datatypes/Vector2.md) offset
of the user's mouse relative to a GUI element.
[AbsolutePosition](GuiObject.md) is measured inside the
screen's GUI inset, while the `x` and `y` arguments of this event are
screen coordinates that include it, so the sample calls
[GetGuiInset()](GuiService.md) to reconcile the two spaces
instead of assuming a fixed inset size.

```lua
local Players = game:GetService("Players")
local GuiService = game:GetService("GuiService")

local CustomScrollingFrame = script.Parent
local SubFrame = CustomScrollingFrame:FindFirstChild("SubFrame")

local mouse = Players.LocalPlayer:GetMouse()

local function getPosition(X, Y)
	local topLeftInset = GuiService:GetGuiInset()

	local gui_X = CustomScrollingFrame.AbsolutePosition.X
	local gui_Y = CustomScrollingFrame.AbsolutePosition.Y

	local pos = Vector2.new(math.abs(X - gui_X), math.abs(Y - gui_Y - topLeftInset.Y))
	print(pos)
end

CustomScrollingFrame.MouseMoved:Connect(getPosition)
```

Note that this event may not fire exactly when the user's mouse enters or
exits a GUI element. Therefore, the `x` and `y` arguments may not match up
perfectly to the coordinates of the GUI's edges.

##### See Also

- [GuiObject.MouseEnter](GuiObject.md)
- [GuiObject.MouseLeave](GuiObject.md)
- [GuiObject.MouseWheelForward](GuiObject.md)
- [GuiObject.MouseWheelBackward](GuiObject.md)


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels, relative to the top
left corner of the screen.


- y (`int`): The mouse's **Y** screen coordinate in pixels, relative to the top
left corner of the screen.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.MouseWheelBackward

Fires when a user scrolls their mouse wheel back when the mouse is over a
GUI element.


The WheelBackward event fires when a user scrolls their mouse wheel back
when the mouse is over a [GuiObject](GuiObject.md) element. It is similar to
[Mouse.WheelBackward](Mouse.md), which fires regardless whether the user's
mouse is over a GUI element.

This event fires merely as an indicator of the wheel's backward movement.
This means that the `x` and `y` mouse coordinate arguments don't change as
a result of this event. These coordinates only change when the mouse
moves, which can be tracked by the [GuiObject.MouseMoved](GuiObject.md) event.

##### See Also

- [GuiObject.MouseEnter](GuiObject.md)
- [GuiObject.MouseLeave](GuiObject.md)
- [GuiObject.MouseMoved](GuiObject.md)
- [GuiObject.MouseWheelForward](GuiObject.md)


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels, relative to the top
left corner of the screen.


- y (`int`): The mouse's **Y** screen coordinate in pixels, relative to the top
left corner of the screen.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.MouseWheelForward

Fires when a user scrolls their mouse wheel forward when the mouse is over
a GUI element.


The WheelForward event fires when a user scrolls their mouse wheel forward
when the mouse is over a [GuiObject](GuiObject.md) element. It is similar to
[Mouse.WheelForward](Mouse.md), which fires regardless whether the user's
mouse is over a GUI element.

This event fires merely as an indicator of the wheel's forward movement.
This means that the **X** and **Y** mouse coordinate arguments do not
change as a result of this event. These coordinates only change when the
mouse moves, which can be tracked by the [GuiObject.MouseMoved](GuiObject.md)
event.

##### See Also

- [GuiObject.MouseEnter](GuiObject.md)
- [GuiObject.MouseLeave](GuiObject.md)
- [GuiObject.MouseMoved](GuiObject.md)
- [GuiObject.MouseWheelBackward](GuiObject.md)


**Parameters**

- x (`int`): The mouse's **X** screen coordinate in pixels, relative to the top
left corner of the screen.


- y (`int`): The **Y** coordinate of the user's mouse.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.SelectionGained

Fired when the GuiObject is being focused on with the Gamepad selector.


This event fires when the Gamepad selector starts focusing on the
[GuiObject](GuiObject.md).

If you want to check from the Gamepad select stops focusing on the GUI
element, you can use the [GuiObject.SelectionLost](GuiObject.md) event.

When a GUI gains selection focus, the value of the
[SelectedObject](GuiService.md) property also changes to
the that gains selection. To determine which GUI gained selection, check
the value of this property.


**Code Samples:** ["GuiObject-SelectionGained1"]

**Security:** None

**Capabilities:** ["UI"]

### GuiObject.SelectionLost

Fired when the Gamepad selector stops focusing on the GuiObject.


This event fires when the Gamepad selector stops focusing on the
[GuiObject](GuiObject.md).

If you want to check from the Gamepad select starts focusing on the GUI
element, you can use the [GuiObject.SelectionGained](GuiObject.md) event.

When a GUI loses selection focus, the value of the
[SelectionObject](GuiService.md) property changes either
to `nil` or to the GUI element that gains selection focus. To determine
which GUI gained selection, or if no GUI is selected, check the value of
this property.


**Code Samples:** ["GuiObject-SelectionLost1"]

**Security:** None

**Capabilities:** ["UI"]

### GuiObject.TouchLongPress

Fires when the player starts, continues and stops long-pressing the UI
element.


This event fires after a brief moment when the player holds their finger
on the UI element using a touch-enabled device. It fires with a table of
[Vector2](../datatypes/Vector2.md) that describe the relative screen positions of the
fingers involved in the gesture. In addition, it fires multiple times:
[UserInputState.Begin](../enums/UserInputState.md) after a brief delay,
[UserInputState.Change](../enums/UserInputState.md) if the player moves their finger during the
gesture, and finally [UserInputState.End](../enums/UserInputState.md). The delay is platform
dependent; in Studio it is a little longer than one second.


**Code Samples:** ["Move-UI-Element-with-TouchLongPress"]

**Parameters**

- touchPositions (`Array`): An array of [Vector2](../datatypes/Vector2.md) that describe the **relative**
positions of the fingers involved in the gesture.


- state (`UserInputState`): A [UserInputState](../enums/UserInputState.md) that describes the state of the gesture:

- Begin fires once at the beginning of the gesture (after the brief
  delay)
- Change fires if the player moves their finger while pressing down
- End fires once at the end of the gesture when they release their
  finger.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.TouchPan

Fires when the player moves their finger on the UI element.


This event fires when the player moves their finger on the UI element
using a touch-enabled device. It fires shortly before
[GuiObject.TouchSwipe](GuiObject.md) would, and does not fire with
[GuiObject.TouchTap](GuiObject.md). This event is useful for allowing the player
to manipulate the position of UI elements on the screen.

This event fires with a table of [Vector2](../datatypes/Vector2.md) that describe the
relative screen positions of the fingers involved in the gesture. In
addition, it fires multiple times: [UserInputState.Begin](../enums/UserInputState.md) after a
brief delay, [UserInputState.Change](../enums/UserInputState.md) when the player moves their
finger during the gesture, and finally with [UserInputState.End](../enums/UserInputState.md).


**Code Samples:** ["Panning-UI-Element"]

**Parameters**

- touchPositions (`Array`): A Luau array of [Vector2](../datatypes/Vector2.md) objects, each indicating the
position of all the fingers involved in the gesture.


- totalTranslation (`Vector2`): Indicates how far the pan gesture has gone from its starting point.


- velocity (`Vector2`): Indicates how quickly the gesture is being performed in each
dimension.


- state (`UserInputState`): Indicates the [UserInputState](../enums/UserInputState.md) of the gesture.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.TouchPinch

Fires when the player performs a pinch or pull gesture using two fingers
on the UI element.


This event fires when the player uses two fingers to make a pinch or pull
gesture on the UI element using a touch-enabled device. A **pinch**
happens when two or more fingers move closer together, and a **pull**
happens when they move apart. This event fires in conjunction with
[GuiObject.TouchPan](GuiObject.md). This event is useful for allowing the player
to manipulate the scale (size) of UI elements on the screen, and is most
often used for zooming features.

This event fires with a table of [Vector2](../datatypes/Vector2.md) that describe the
relative screen positions of the fingers involved in the gesture. In
addition, it fires multiple times: [UserInputState.Begin](../enums/UserInputState.md) after a
brief delay, [UserInputState.Change](../enums/UserInputState.md) when the player moves a finger
during the gesture, and finally with [UserInputState.End](../enums/UserInputState.md). It should
be noted that the scale should be used **multiplicatively**.


**Code Samples:** ["Pinch-Pull-Scaling"]

**Parameters**

- touchPositions (`Array`): A Luau array of [Vector2](../datatypes/Vector2.md) objects, each indicating the
position of all the fingers involved in the pinch gesture.


- scale (`float`): A float that indicates the difference from the beginning of the pinch
gesture.


- velocity (`float`): A float indicating how quickly the pinch gesture is happening.


- state (`UserInputState`): Indicates the [UserInputState](../enums/UserInputState.md) of the gesture.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.TouchRotate

Fires when the player performs a rotation gesture using two fingers on the
UI element.


This event fires when the player uses two fingers to make a pinch or pull
gesture on the UI element using a touch-enabled device. Rotation occurs
when the angle of the line between two fingers changes. This event fires
in conjunction with [GuiObject.TouchPan](GuiObject.md). This event is useful for
allowing the player to manipulate the rotation of UI elements on the
screen.

This event fires with a table of [Vector2](../datatypes/Vector2.md) that describe the
relative screen positions of the fingers involved in the gesture. In
addition, it fires multiple times: [UserInputState.Begin](../enums/UserInputState.md) after a
brief delay, [UserInputState.Change](../enums/UserInputState.md) when the player moves a finger
during the gesture, and finally with [UserInputState.End](../enums/UserInputState.md).


**Code Samples:** ["Touch-Rotation"]

**Parameters**

- touchPositions (`Array`): A Luau array of [Vector2](../datatypes/Vector2.md) objects, each indicating the
position of all the fingers involved in the gesture.


- rotation (`float`): A float indicating how much the rotation has gone from the start of
the gesture.


- velocity (`float`): A float that indicates how quickly the gesture is being performed.


- state (`UserInputState`): Indicates the [UserInputState](../enums/UserInputState.md) of the gesture.


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.TouchSwipe

Fires when the player performs a swipe gesture on the UI element.


This event fires when the player performs a swipe gesture on the UI
element using a touch-enabled device. It fires with the direction of the
gesture (Up, Down, Left or Right) and the number of touch points involved
in the gesture. Swipe gestures are often used to change tabs in mobile
UIs.


**Code Samples:** ["Bouncing-Color-Picker"]

**Parameters**

- swipeDirection (`SwipeDirection`): A [SwipeDirection](../enums/SwipeDirection.md) indicating the direction of the swipe gesture
(Up, Down, Left or Right).


- numberOfTouches (`int`): The number of touch points involved in the gesture (usually 1).


**Security:** None

**Capabilities:** ["UI"]

### GuiObject.TouchTap

Fires when the player performs a tap gesture on the UI element.


This event fires when the player performs a tap gesture on the UI element
using a touch-enabled device. A tap is a quick single touch without any
movement involved (a longer press would fire
[GuiObject.TouchLongPress](GuiObject.md), and moving during the touch would fire
[GuiObject.TouchPan](GuiObject.md) and/or [GuiObject.TouchSwipe](https://create.roblox.com/docs/reference/engine/classes/GuiObject.md%29). It fires
with a table of [Vector2](../datatypes/Vector2.md) objects that describe the relative
positions of the fingers involved in the gesture.


**Code Samples:** ["Tap-Transparency-Toggle"]

**Parameters**

- touchPositions (`Array`): An array of [Vector2](../datatypes/Vector2.md) that describe the **relative**
positions of the fingers involved in the gesture.


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#guiobject) — 48 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
