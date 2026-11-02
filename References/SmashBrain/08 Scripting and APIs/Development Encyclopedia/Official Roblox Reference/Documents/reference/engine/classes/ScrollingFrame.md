---
title: ScrollingFrame — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ScrollingFrame.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScrollingFrame.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScrollingFrame

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScrollingFrame.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

`ScrollingFrame` is a special [Frame](Frame.md) type with built-in scrolling
interactivity and different ways to customize how the scrolling works.


`ScrollingFrame` is a special [Frame](Frame.md) type with built-in scrolling
interactivity and different ways to customize how the scrolling works.

[Upstream media: Example ScrollingFrame on the screen containing a tabbed category bar and a list of magical items for the player to consider purchasing.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Example.jpg)


**Inherits:** [GuiObject](GuiObject.md)

**Memory Category:** Gui

## Properties

### ScrollingFrame.AbsoluteCanvasSize

The size of the area that is scrollable, in offsets.


The size of the area that is scrollable, in offsets. This property is set
to the maximum of the [CanvasSize](ScrollingFrame.md)
property and the size of the children if
[AutomaticCanvasSize](ScrollingFrame.md) is set to
something other than [AutomaticSize.None](../enums/AutomaticSize.md).


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Scrolling

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.AbsoluteWindowSize

The size of the frame, in offsets, without the scroll bars.


The size of the frame, in offsets, without the scroll bars. This read-only
property represents the visible content area of the `ScrollingFrame`: the
frame's [AbsoluteSize](GuiBase2d.md) minus the space
occupied by any currently visible scroll bar gutters
([ScrollBarThickness](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame.md%29). If no
scroll bars are visible, this equals the frame's absolute size.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** Unsafe

**Category:** Scrolling

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.AutomaticCanvasSize

Determines whether [ScrollingFrame.CanvasSize](ScrollingFrame.md) is resized based on
child content.


This property is used to automatically size parent UI objects based on the
size of its descendants. You can use this property to dynamically add text
and other content to a `ScrollingFrame` at edit or run time and the size
will adjust to fit that content.

When this property is set to an [AutomaticSize](../enums/AutomaticSize.md) value other than
[None](../enums/AutomaticSize.md),
[AbsoluteCanvasSize](ScrollingFrame.md) may resize
depending on its child content.


**Type:** AutomaticSize

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.BottomImage

Image that displays on the bottom of a vertical scroll bar, or the right
of a horizontal scroll bar (rotated 90&deg; counterclockwise for a
horizontal scroll bar).


Image that displays on the bottom of a vertical scroll bar, or the right
of a horizontal scroll bar (rotated 90&deg; counterclockwise for a
horizontal scroll bar).

[Upstream media: Diagram showing the three image asset elements which construct a scrolling frame](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Scroll-Bar-Elements.png)


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.BottomImageContent

The [Content](../datatypes/Content.md)-typed equivalent of
[BottomImage](ScrollingFrame.md).


Image that displays on the bottom of a vertical scroll bar, or the right
of a horizontal scroll bar (rotated 90&deg; counterclockwise for a
horizontal scroll bar). Only supports asset URIs as textures.

[Upstream media: Diagram showing the three image asset elements which construct a scrolling frame](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Scroll-Bar-Elements.png)


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.CanvasPosition

Reflects the **current** positional offset of the canvas within the frame,
in pixels, and sets the position of scroll bars accordingly.


Reflects the **current** positional offset of the canvas within the frame,
in pixels, and sets the position of scroll bars accordingly. Note that
this property doesn't do anything if scroll bars aren't visible.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.CanvasSize

Determines the size of the scrollable area.


Determines the size of the scrollable area. For an adaptive alternative
based on the overall size of children within the `ScrollingFrame`,
consider using
[AutomaticCanvasSize](ScrollingFrame.md).


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.ElasticBehavior

Determines if and when elastic scrolling is allowed on touch‑enabled
devices.


This property determines if and when elastic scrolling is allowed on
touch‑enabled devices. Defaults to [WhenScrollable](../enums/ElasticBehavior.md).


**Type:** ElasticBehavior

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.HorizontalScrollBarInset

Indicates whether [CanvasSize](ScrollingFrame.md) is inset by
[ScrollBarThickness](ScrollingFrame.md) on the
horizontal axis.


Indicates whether the scrollable canvas is inset by
[ScrollBarThickness](ScrollingFrame.md) to account
for the horizontal scroll bar. Because the horizontal scroll bar occupies
space along the bottom edge, this inset reduces the canvas height.
Defaults to [ScrollBarInset.None](../enums/ScrollBarInset.md).

- [None](../enums/ScrollBarInset.md) — the canvas is never inset; content may be
  obscured behind the horizontal scroll bar when it is visible.
- [ScrollBar](../enums/ScrollBarInset.md) — the canvas is inset only while the
  horizontal scroll bar is visible.
- [Always](../enums/ScrollBarInset.md) — the canvas is always inset regardless of
  whether the horizontal scroll bar is visible.


**Type:** ScrollBarInset

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.MidImage

Image which spans the area between
[TopImage](ScrollingFrame.md) and
[BottomImage](ScrollingFrame.md) (rotated 90&deg;
counterclockwise for a horizontal scroll bar).


Image which spans the area between
[TopImage](ScrollingFrame.md) and
[BottomImage](ScrollingFrame.md) (rotated 90&deg;
counterclockwise for a horizontal scroll bar). This image automatically
scales to fill the space between the cap segments.

[Upstream media: Diagram showing the three image asset elements which construct a scrolling frame](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Scroll-Bar-Elements.png)


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.MidImageContent

The [Content](../datatypes/Content.md)-typed equivalent of
[MidImage](ScrollingFrame.md).


Image which spans the area between
[TopImageContent](ScrollingFrame.md) and
[BottomImageContent](ScrollingFrame.md) (rotated
90&deg; counterclockwise for a horizontal scroll bar). This image
automatically scales to fill the space between the cap segments. Only
supports asset URIs as textures.

[Upstream media: Diagram showing the three image asset elements which construct a scrolling frame](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Scroll-Bar-Elements.png)


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.ScrollBarImageColor3

Determines how the rendered scroll bar images are colorized.


Determines how the scroll bar images
([TopImage](ScrollingFrame.md),
[MidImage](ScrollingFrame.md),
[BottomImage](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame.md%29) are colorized. When set to
white, no colorization occurs. This property is useful for reusing image
assets; if the source images are completely white with transparency, you
can set the color of the entire scroll bar at once.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.ScrollBarImageTransparency

Determines the opacity of the scroll bar images.


Determines the opacity of the scroll bar images
([TopImage](ScrollingFrame.md),
[MidImage](ScrollingFrame.md),
[BottomImage](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame.md%29). A value of `0` is
completely opaque and a value of `1` is completely transparent
(invisible).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.ScrollBarThickness

Thickness of the scroll bar in pixels; applies to both horizontal and
vertical scroll bars.


Thickness of the scroll bar in pixels; applies to both horizontal and
vertical scroll bars. If set to `0`, no scroll bars are rendered.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.ScrollingDirection

Determines the direction(s) in which scrolling is allowed.


This property determines the direction(s) in which scrolling is allowed.
If scrolling is disallowed in a direction, the associated scroll bar will
not appear. Defaults to [ScrollingDirection.XY](../enums/ScrollingDirection.md).


**Type:** ScrollingDirection

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.ScrollingEnabled

Determines whether scrolling is allowed on the frame.


Determines whether scrolling is allowed on the frame. If `false`, no
scroll bars will be rendered.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.TopImage

Image which displays on the top of a vertical scroll bar, or the left of a
horizontal scroll bar (rotated 90&deg; counterclockwise for a horizontal
scroll bar).


Image which displays on the top of a vertical scroll bar, or the left of a
horizontal scroll bar (rotated 90&deg; counterclockwise for a horizontal
scroll bar).

[Upstream media: Diagram showing the three image asset elements which construct a scrolling frame](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Scroll-Bar-Elements.png)


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.TopImageContent

The [Content](../datatypes/Content.md)-typed equivalent of
[TopImage](ScrollingFrame.md).


Image which displays on the top of a vertical scroll bar, or the left of a
horizontal scroll bar (rotated 90&deg; counterclockwise for a horizontal
scroll bar). Only supports asset URIs as textures. Defaults to the
built-in scroll bar top cap texture
(`rbxasset://textures/ui/Scroll/scroll-top.png`).

[Upstream media: Diagram showing the three image asset elements which construct a scrolling frame](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScrollingFrame-Scroll-Bar-Elements.png)


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.VerticalScrollBarInset

Indicates whether [CanvasSize](ScrollingFrame.md) is inset by
[ScrollBarThickness](ScrollingFrame.md) on the
vertical axis.


Indicates whether the scrollable canvas is inset by
[ScrollBarThickness](ScrollingFrame.md) to account
for the vertical scroll bar. Because the vertical scroll bar occupies
space along a side edge, this inset reduces the canvas width. Defaults to
[ScrollBarInset.None](../enums/ScrollBarInset.md).

- [None](../enums/ScrollBarInset.md) — the canvas is never inset; content may be
  obscured behind the vertical scroll bar when it is visible.
- [ScrollBar](../enums/ScrollBarInset.md) — the canvas is inset only while the
  vertical scroll bar is visible.
- [Always](../enums/ScrollBarInset.md) — the canvas is always inset regardless of
  whether the vertical scroll bar is visible.


**Type:** ScrollBarInset

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScrollingFrame.VerticalScrollBarPosition

Indicates whether the vertical scroll bar is positioned to the left or
right of the canvas.


Indicates whether the vertical scroll bar is positioned to the left or
right of the canvas. Defaults to [VerticalScrollBarPosition.Right](../enums/VerticalScrollBarPosition.md).


**Type:** VerticalScrollBarPosition

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scrolling

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### ScrollingFrame:GetScrollVelocity

Returns a [Vector2](../datatypes/Vector2.md) representing the current inertial scroll
velocity after the user stops their input.


Returns a [Vector2](../datatypes/Vector2.md) representing the current inertial scroll
velocity after the user stops their input, for example lifts their finger
off the `ScrollingFrame` on a touch-enabled device.

Note that this method may only produce noticable data on an actual device
or in an emulated scenario from Studio's **Device&nbsp;Emulator**.


**Returns**

- result (`Vector2`): The current inertial scroll velocity in pixels per second on each
axis, or `(0, 0)` if the frame is not coasting.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### ScrollingFrame:ResetScrollVelocity

Resets the inertial scroll velocity of the `ScrollingFrame` to `0` on both
axes.


Resets the inertial scroll velocity of the `ScrollingFrame` to `0` on both
axes.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#scrollingframe) — 21 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
