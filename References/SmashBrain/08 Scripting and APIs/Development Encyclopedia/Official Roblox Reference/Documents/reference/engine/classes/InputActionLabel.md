---
title: InputActionLabel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/InputActionLabel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputActionLabel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputActionLabel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputActionLabel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [GuiObject](GuiObject.md) that automatically displays the keybinding for an action
as text or an image.


`InputActionLabel` is a drag-and-drop [GuiObject](GuiObject.md) that automatically
shows the appropriate key or icon for an [InputAction](InputAction.md) based on the
player's current input device (keyboard/mouse, gamepad, touch, VR). When the
player switches devices or the binding is rebound, the label updates instantly
without scripting.

Rendering of the `InputActionLabel` depends on the [InputAction](InputAction.md) (linked
through [InputActionLabel.InputAction](https://create.roblox.com/docs/reference/engine/classes/InputActionLabel.md%29) and that action's child
[InputBindings](InputBinding.md). As the label resolves what to show, it
follows this order:

1. **Custom Images** — If child [InputBindings](InputBinding.md) have their
   [DisplayImage](InputBinding.md) property set, the label
   renders those images directly, optionally modified by
   [ImageColor3](InputActionLabel.md) and
   [ImageTransparency](InputActionLabel.md).

2. **Platform Key Images** — Lacking custom images, the label renders
   platform-provided images for child [InputBindings](InputBinding.md)
   through [UserInputService:GetImageForKeyCode()](UserInputService.md), if such images are
   available. Composite bindings with modifiers show multiple icons with `+`
   separators.

3. **Custom Names** — Lacking available images, if child
   [InputBindings](InputBinding.md) have their
   [DisplayName](InputBinding.md) property set, the label
   renders that text in a style defined by
   [FontFace](InputActionLabel.md),
   [TextColor3](InputActionLabel.md),
   [TextSize](InputActionLabel.md),
   [TextTransparency](InputActionLabel.md),
   [TextWrapped](InputActionLabel.md),
   [TextXAlignment](InputActionLabel.md), and
   [TextYAlignment](InputActionLabel.md).

4. **Platform Key Strings** — Lacking all of the above, the label renders
   platform-provided strings through
   [UserInputService:GetStringForKeyCode()](UserInputService.md).

5. If no [InputAction](InputAction.md) is assigned or no child [InputBinding](InputBinding.md)
   exists, the label renders a placeholder icon.


**Inherits:** [GuiObject](GuiObject.md)

**Memory Category:** Gui

## Properties

### InputActionLabel.FontFace

Determines the font used to render text.


This property is similar to [TextLabel.FontFace](TextLabel.md) and determines the
font family, weight, and style used when the label renders in a text mode.


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.ImageColor3

Determines how rendered label images will be colorized.


This property determines how label images are colorized. When set to
white, no colorization occurs. This property is useful for reusing image
assets; if the source images are completely white with transparency, you
can set the entire label color at once with this property.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.ImageTransparency

Determines the transparency of rendered label images.


This property determines the alpha of rendered label images. A value of
`0` is completely opaque and a value of `1` is completely transparent
(invisible).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.InputAction

The [InputAction](InputAction.md) whose preferred binding this label displays.


The [InputAction](InputAction.md) instance for which to have the label automatically
resolve and display its preferred binding. When the binding changes (due
to rebinding or input device switching), the label updates automatically.

Setting this to `nil` clears the display and shows the placeholder.


**Type:** InputAction

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.ResolvedImageContent

Read-only. The resolved image content currently being displayed.


Contains the [Content](../datatypes/Content.md) of the first resolved image when the label
renders in an image mode. Empty when in text or placeholder mode. This is
a read-only property set by the engine when the binding resolves.


**Type:** Content

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### InputActionLabel.ResolvedText

The resolved key name string currently being displayed.


Contains the composed key name string such as `Ctrl + Shift + Space` when
the label renders in text mode. Empty when the label renders in image or
placeholder mode. This is a read-only property set by the engine when the
binding resolves.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### InputActionLabel.TextColor3

Determines the color of rendered text.


This property determines the color of all text rendered by the label.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.TextSize

Determines the line height of text in offsets.


Controls the font size in pixels for text mode rendering. Value is clamped
between `1` and `200`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.TextTransparency

Determines the transparency of rendered text.


This property determines the transparency of all text rendered by the
label.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.TextWrapped

Determines if text wraps to multiple lines within the label's space.


When `true`, text renders on multiple lines within the label's space so
that [TextSize](InputActionLabel.md) lines never exceed the
[GuiBase2d.AbsoluteSize](GuiBase2d.md) of the object. This is achieved by breaking
long lines of text into multiple lines.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.TextXAlignment

Determines the horizontal alignment of rendered text.


This property determines the horizontal alignment of text rendered within
the label's space.


**Type:** TextXAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### InputActionLabel.TextYAlignment

Determines the vertical alignment of rendered text.


This property determines the vertical alignment of text rendered within
the label's space.


**Type:** TextYAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#inputactionlabel) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
