---
title: UIPageLayout — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIPageLayout.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIPageLayout

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Positions sibling UI elements as full-size pages in a single row or column
that users can scroll or animate through one page at a time.


Creates a paged viewing window, like the home screen of a mobile device. You
can use a UIPageLayout by parenting it to a GuiObject. The UIPageLayout will
then apply itself to all of its GuiObject siblings.


**Inherits:** [UIGridStyleLayout](UIGridStyleLayout.md)

**Memory Category:** Instances

## Properties

### UIPageLayout.Animated

Whether or not to animate transitions between pages.


When set to true, page transitions use the configured
[UIPageLayout.EasingStyle](UIPageLayout.md), [UIPageLayout.EasingDirection](UIPageLayout.md),
and [UIPageLayout.TweenTime](UIPageLayout.md) to animate the movement between pages.
When set to false, page transitions are instantaneous. Defaults to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.Circular

Whether or not the page layout wraps around at the ends.


When set to true, navigating past the last page wraps around to the first
page, and navigating before the first page wraps to the last. Animated
transitions take the shortest rotational path around the wrap boundary.
When set to false, navigation stops at the first and last pages. Defaults
to `false`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.CurrentPage

The page that is either currently being displayed or is the target of the
current animation.


A read-only reference to the [GuiObject](GuiObject.md) sibling that is currently
displayed or is the target of an in-progress animation. The layout updates
this property when pages change via [UIPageLayout:Next()](UIPageLayout.md),
[UIPageLayout:Previous()](UIPageLayout.md), [UIPageLayout:JumpTo()](UIPageLayout.md),
[UIPageLayout:JumpToIndex()](UIPageLayout.md), or through user input (touch swipe,
scroll wheel, or gamepad). If no page has been explicitly navigated to, it
defaults to the first visible [GuiObject](GuiObject.md) sibling in layout order.


**Type:** GuiObject

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.EasingDirection

The easing direction to use when performing an animation.


Determines the direction component of the easing function applied during
animated page transitions. Combined with [UIPageLayout.EasingStyle](UIPageLayout.md)
to form the full tween curve. Only takes effect when
[UIPageLayout.Animated](UIPageLayout.md) is true. Defaults to
[EasingDirection.Out](../enums/EasingDirection.md).


**Type:** EasingDirection

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.EasingStyle

The easing style to use when performing an animation.


Determines the easing curve applied during animated page transitions.
Combined with [UIPageLayout.EasingDirection](UIPageLayout.md) to form the full tween
curve. Only takes effect when [UIPageLayout.Animated](UIPageLayout.md) is true.
Defaults to [EasingStyle.Back](../enums/EasingStyle.md).


**Type:** EasingStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.GamepadInputEnabled

Controls the overrides of `NextSelection{Up, Down, Left, Right}`. Defaults
to true.


When set to true, the layout overrides sibling
[GuiObject.NextSelectionLeft](GuiObject.md) and
[GuiObject.NextSelectionRight](GuiObject.md) (for horizontal fill direction) or
[GuiObject.NextSelectionUp](GuiObject.md) and [GuiObject.NextSelectionDown](GuiObject.md)
(for vertical fill direction) so that gamepad directional navigation moves
between pages. Additionally, the L1 and R1 bumper buttons advance to the
previous and next page respectively. When false, gamepad input does not
interact with the layout. Defaults to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.Padding

Determines the amount that pages are separated from each other by.


Determines the amount that pages are separated from each other by. Can be
set either using scale (Percentage of parent's size in the current
direction) or offset (a static spacing value, similar to pixel size).


**Type:** UDim

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.ScrollWheelInputEnabled

Controls the use of scroll wheel, in case that it is intended for
something else. Defaults to true.


When set to true, mouse scroll wheel input navigates between pages.
Scrolling up moves to the previous page and scrolling down moves to the
next page. Set this to false when the scroll wheel is intended for other
interactions in the UI. Defaults to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.TouchInputEnabled

Controls touch scrolling, in case this is a non-interactive layout.
Defaults to true.


When set to true, touch-based swipe gestures navigate between pages. Set
this to false for layouts where touch input should not trigger page
transitions, such as non-interactive displays. Defaults to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Input

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIPageLayout.TweenTime

The length of the animation.


The duration, in seconds, of the animated transition when navigating
between pages. The value is clamped to a minimum of 0.01. Only takes
effect when [UIPageLayout.Animated](UIPageLayout.md) is true. Defaults to `1`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

## Methods

### UIPageLayout:JumpTo

If the `page` is in the UIPageLayout, then it sets
[UIPageLayout.CurrentPage](UIPageLayout.md) to it and animates to it. If the circular
layout is enabled, it will take the shortest path to this page.


Navigates to a specific page within the layout. The `page` argument must
be a [GuiObject](GuiObject.md) that is a visible sibling managed by this layout;
passing `nil` or an instance that is not part of the layout throws an
error. Sets [UIPageLayout.CurrentPage](UIPageLayout.md) to the target and animates
the transition (or jumps instantly if [UIPageLayout.Animated](UIPageLayout.md) is
false). When [UIPageLayout.Circular](UIPageLayout.md) is true, the animation takes
the shortest rotational path to the target page.


**Parameters**

- page (`Instance`): The [GuiObject](GuiObject.md) sibling to navigate to.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### UIPageLayout:JumpToIndex

If the index is `>= 0` and less than the size of the layout, this method
acts like [UIPageLayout:JumpTo()](UIPageLayout.md). Out-of-bounds indices are wrapped
modulo the page count to determine the target page.


Navigates to the page at the given zero-based `index` in layout order. If
the index is within the valid range (0 to page count minus 1), this method
behaves like [UIPageLayout:JumpTo()](UIPageLayout.md). Out-of-bounds indices are
wrapped modulo the page count to determine the final page.


**Parameters**

- index (`int`): The zero-based position of the target page in layout order.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### UIPageLayout:Next

Sets [UIPageLayout.CurrentPage](UIPageLayout.md) to the page after the current page
and animates to it, or does nothing if there isn't a next page.


Advances [UIPageLayout.CurrentPage](UIPageLayout.md) to the next page in layout order
and animates the transition (or jumps instantly if
[UIPageLayout.Animated](UIPageLayout.md) is false). If the current page is already
the last page and [UIPageLayout.Circular](UIPageLayout.md) is false, this method does
nothing. If [UIPageLayout.Circular](UIPageLayout.md) is true, it wraps from the last
page to the first.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### UIPageLayout:Previous

Sets [UIPageLayout.CurrentPage](UIPageLayout.md) to the page before the current page
and animates to it, or does nothing if there isn't a previous page.


Moves [UIPageLayout.CurrentPage](UIPageLayout.md) to the previous page in layout
order and animates the transition (or jumps instantly if
[UIPageLayout.Animated](UIPageLayout.md) is false). If the current page is already
the first page and [UIPageLayout.Circular](UIPageLayout.md) is false, this method
does nothing. If [UIPageLayout.Circular](UIPageLayout.md) is true, it wraps from the
first page to the last.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### UIPageLayout.PageEnter

Fires when a page comes into view, and is going to be rendered.


Fires when a sibling page's bounding rect begins intersecting the parent's
clip region, causing it to become visible and rendered. The `page`
parameter is the [GuiObject](GuiObject.md) that entered view. This event fires on
the frame the page's visibility flips from hidden to shown, whether due to
an animated transition, a programmatic jump, or user input scrolling.


**Parameters**

- page (`Instance`): The [GuiObject](GuiObject.md) that entered view.


**Security:** None

**Capabilities:** ["UI"]

### UIPageLayout.PageLeave

Fires when a page leaves view, and will not be rendered.


Fires when a sibling page's bounding rect stops intersecting the parent's
clip region, causing it to become hidden and no longer rendered. The
`page` parameter is the [GuiObject](GuiObject.md) that left view. This event fires
on the frame the page's visibility flips from shown to hidden, whether due
to an animated transition, a programmatic jump, or user input scrolling.


**Parameters**

- page (`Instance`): The [GuiObject](GuiObject.md) that left view.


**Security:** None

**Capabilities:** ["UI"]

### UIPageLayout.Stopped

Fires when an animation to [UIPageLayout.CurrentPage](UIPageLayout.md) is completed
without being canceled, and the view stops scrolling.


Fires when a page-navigation animation reaches its target without being
interrupted by new input, and the view comes to rest. The `currentPage`
parameter is the [GuiObject](GuiObject.md) now displayed. This event does not fire
for programmatic transitions made while [UIPageLayout.Animated](UIPageLayout.md) is
false, since those snap to the target page instantly.


**Parameters**

- currentPage (`Instance`): The [GuiObject](GuiObject.md) now displayed after the transition completed.


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uipagelayout) — 17 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
