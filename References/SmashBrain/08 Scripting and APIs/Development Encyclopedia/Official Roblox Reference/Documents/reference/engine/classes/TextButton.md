---
title: TextButton — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextButton.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextButton

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A 2D user interface element that displays interactive text.


A [TextButton](TextButton.md) behaves similarly to [TextLabel](TextLabel.md) in regards to
rendering, with the additional behaviors of a [GuiButton](GuiButton.md).

You can disable text rendering by setting
[TextTransparency](TextButton.md) to `1`. This will result
in a plain rectangle that can be used as a button.


**Inherits:** [GuiButton](GuiButton.md)

**Memory Category:** Gui

## Properties

### TextButton.ContentText

A copy of [TextButton.Text](TextButton.md) that contains exactly what is being
rendered by the [TextButton](TextButton.md).


This property provides a copy of [Text](TextButton.md) that
contains exactly what is being rendered by the [TextButton](TextButton.md). This is
useful for eliminating style tags used for
[rich text](../../../ui/rich-text.md) markup; for example, when
[RichText](TextButton.md) is enabled, the
[ContentText](TextButton.md) property shows the text as it
appears to the user.

<table>
    <thead>
        <tr>
            <th>RichText</th>
            <th>Text</th>
            <th>ContentText</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>false</code></td>
            <td>&lt;b&gt;Hello,&lt;br/&gt; world!&lt;/b&gt;</td>
            <td>&lt;b&gt;Hello,&lt;br/&gt; world!&lt;/b&gt;</td>
        </tr>
        <tr>
            <td><code>true</code></td>
            <td>&lt;b&gt;Hello,&lt;br/&gt; world!&lt;/b&gt;</td>
            <td>Hello,
 world!</td>
        </tr>
    </tbody>
  </table>


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### TextButton.Font

Determines the font used to render text.


This property selects one of several pre-defined fonts with which the
[TextButton](TextButton.md) will render its text. Some fonts have bold, italic
and/or light variants.

With the exception of the [Font.Legacy](../enums/Font.md) font, each font will render
text with the line height equal to the
[TextSize](TextButton.md) property.

The [Font.Code](../enums/Font.md) font is the only monospace font. It has the unique
property that each character has the exact same width and height ratio of
1:2, where the width of each character is approximately half the
[TextSize](TextButton.md) property.

This property is kept in sync with the
[FontFace](TextButton.md) property.


**Code Samples:** ["Show-All-Fonts"]

**Type:** Enum.Font

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### TextButton.FontFace

Determines the font used to render text.


This property is similar to the [Font](TextButton.md) property but
allows setting fonts that don't exist in [Font](../enums/Font.md).

This property is kept in sync with the [Font](TextButton.md)
property, such that when setting [FontFace](TextButton.md), the
font is set to the corresponding [Font](../enums/Font.md) value or to
[Font.Unknown](../enums/Font.md) if there are no matches.


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.FontSize

Determines the font size to be used.


This property determines the font size to be used.


**Type:** FontSize

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated in favor of `Class.TextButton|TextSize` which
is an integer and not an enum and thus offers far more options for sizes.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### TextButton.LineHeight

Scales the spacing between lines of text in the [TextButton](TextButton.md).


Controls the height of lines as a multiple of the font's `em` square size
by scaling the spacing between lines of text in the [TextButton](TextButton.md).
Valid values range from `1.0` to `3.0`, defaulting to `1.0`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.LocalizedText

Sets whether a [TextButton](TextButton.md) should be [GuiBase2d.Localize](GuiBase2d.md) or
not.


This property sets whether a [TextButton](TextButton.md) should regard
[GuiBase2d.Localize](GuiBase2d.md) or not.


**Type:** string

**Tags:** ["Hidden", "ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.MaxVisibleGraphemes

The maximum number of graphemes the [TextButton](TextButton.md) can show.


This property controls the maximum number of graphemes (or units of text)
that are shown on the [TextButton](TextButton.md). It is primarily provided as an
easy way to create a
[typewriter effect](../../../ui/animation.md#typewriter-effect) where the
characters appear one at a time.

Changing the property does not change the position or size of the visible
graphemes; the layout will be calculated as if all graphemes are visible.

Setting the property to `-1` disables the limit and shows the entirety of
the [Text](TextButton.md).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.OpenTypeFeatures

Applies OpenType font features, such as stylistic sets, to the text
rendered by the [TextButton](TextButton.md).


A comma-separated list of
[OpenType](https://learn.microsoft.com/typography/opentype/spec/featuretags)
feature tags applied to text rendered by the [TextButton](TextButton.md) (for
example, `zero` for slashed zeros). Whitespace around each tag is ignored.
Defaults to an empty string, which applies no additional features.

Only a supported subset of tags is applied. If a tag can't be parsed,
isn't supported, or uses unsupported partial enabling with brackets, all
tags are discarded.
[OpenTypeFeaturesError](TextButton.md).


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.OpenTypeFeaturesError

Read-only property that contains the error message, if any, produced while
applying [OpenTypeFeatures](TextButton.md).


Read-only message produced when a tag in
[OpenTypeFeatures](TextButton.md) can't be applied —
for example, when a tag fails to parse, isn't supported, or uses
unsupported partial (bracketed) enabling. Empty while the current
[OpenTypeFeatures](TextButton.md) value applies
successfully.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.RichText

Determines whether the [TextButton](TextButton.md) renders its text using rich text
formatting.


This property determines whether the [TextButton](TextButton.md) renders its text
using [rich text](../../../ui/rich-text.md) markup to style sections of
the string in bold, italics, specific colors, and more.

To use rich text, simply include rich text formatting tags in the
[Text](TextButton.md) string.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.Text

Determines the string rendered by the [TextButton](TextButton.md).


This property determines the text content rendered by the
[TextButton](TextButton.md). The visual properties of the string rendered to the
screen is determined by [TextColor3](TextButton.md),
[TextTransparency](TextButton.md),
[TextSize](TextButton.md), [Font](TextButton.md),
[TextScaled](TextButton.md),
[TextWrapped](TextButton.md),
[TextXAlignment](TextButton.md) and
[TextYAlignment](TextButton.md).

It is possible to render emoji such as 🔒 and other symbols which aren't
affected by the [TextColor3](TextButton.md) property. These
can be pasted into [Script](Script.md) and [LocalScript](LocalScript.md) objects, as well
as the field within the [Properties](../../../studio/properties.md)
window.

This property may contain newline characters. Similarly, this property may
contain a tab character, but it will render as a space instead.


**Code Samples:** ["Fading-Banner", "Emoji-in-Text"]

**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextBounds

Read-only property which reflects the absolute size of rendered text in
offsets.


This read-only property reflects the absolute size of rendered text in
offsets, meaning that if you try to fit text into a rectangle, this
property would reflect the minimum dimensions of the rectangle you'd need
in order to fit the text.

Using [TextService:GetTextSize()](TextService.md), you can predict what
[TextBounds](TextButton.md) will be given a string,
[Font](TextButton.md), [TextSize](TextButton.md), and
frame size.


**Type:** Vector2

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### TextButton.TextColor

Determines the color of text.


This property determines the color of text.


**Type:** BrickColor

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.TextButton.TextColor3` which
should be used in all new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### TextButton.TextColor3

Determines the color of rendered text.


This property determines the color of all the text rendered by the
[TextButton](TextButton.md) element.


**Code Samples:** ["Countdown-Text"]

**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextDirection

Direction in which the text is rendered.


[TextDirection](../enums/TextDirection.md) in which the text is rendered.


**Type:** TextDirection

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextFits

A boolean representation of whether the button's text fits within the size
of it.


A boolean representation of whether the button's text fits within the size
of it.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["UI"]

### TextButton.TextScaled

Changes whether text is resized to fit within the [TextButton](TextButton.md).


This property determines whether text is scaled so that it fills the
button's entire space. When enabled, [TextSize](TextButton.md)
is ignored and [TextWrapped](TextButton.md) is automatically
enabled. This property is useful for rendering text elements within
[BillboardGuis](BillboardGui.md). When this property is used for
[on-screen UI](../../../ui/on-screen-containers.md), it may be helpful to
use a [UITextSizeConstraint](UITextSizeConstraint.md) to restrict the range of possible text
sizes.

##### Automatic Sizing

It's recommended that you avoid usage of
[TextScaled](TextButton.md) and adjust UI to take advantage
of the [AutomaticSize](GuiObject.md) property instead.
Here are the core differences between the two properties:

- [TextScaled](TextButton.md) scales the content (text) to
  accommodate the UI. Without careful consideration, some text may become
  unreadable if scaled too small.

- [AutomaticSize](GuiObject.md) resizes the UI to
  accommodate content while maintaining a consistent font size. For more
  information, see [here](../../../ui/size-modifiers.md#automatic-sizing).

Additionally, it's recommended that you avoid applying both
[AutomaticSize](GuiObject.md) and
[TextScaled](TextButton.md) and to the same
[TextButton](TextButton.md). [AutomaticSize](GuiObject.md)
determines the maximum amount of available space that a [GuiObject](GuiObject.md)
can use (in this case, text), while
[TextScaled](TextButton.md) uses the available space
determined by [AutomaticSize](GuiObject.md) to scale the
font size up to the maximum font size (100) if there are no size
constraints.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextSize

Determines the line height of text in offsets.


This property determines the height of one line of rendered text. The unit
is in offsets, not points (which is used in most document editing
programs). The [Font.Legacy](../enums/Font.md) font does not hold this property.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextStrokeColor3

Determines the color of the text stroke (outline).


This property sets the color of the stroke, or outline, of rendered text.
Along with
[TextStrokeTransparency](TextButton.md), it
determines the final visual appearance of the text stroke.

As a powerful alternative which supports color gradients, see
[UIStroke](UIStroke.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextStrokeTransparency

Determines the transparency of the text stroke (outline).


This property sets the transparency of the stroke, or outline, of rendered
text. Along with [TextStrokeColor3](TextButton.md), it
determines the final visual appearance of the text stroke.

Note that text stroke is multiple renderings of the same transparency, so
this property is essentially multiplicative on itself four times over.
Therefore, it's recommended to set
[TextStrokeTransparency](TextButton.md) to a
value in the range of `0.75` to `1` for more a more subtle effect.

As a powerful alternative which supports color gradients, see
[UIStroke](UIStroke.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextTransparency

Determines the transparency of rendered text.


This property determines the transparency of all the text rendered by the
[TextButton](TextButton.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextTruncate

Controls the truncation of the text displayed in the [TextButton](TextButton.md).


Controls the truncation of the text displayed in the [TextButton](TextButton.md).


**Type:** TextTruncate

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextWrap

Determines whether or not text should wrap at the edges of the
[TextButton](TextButton.md) element's space.


This property determines whether or not text should wrap at the edges of
the [TextButton](TextButton.md) element's space.


**Type:** boolean

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.TextButton.TextWrapped` which
should be used in all new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### TextButton.TextWrapped

Determines if text wraps to multiple lines within the [TextButton](TextButton.md)
element's space, truncating excess text.


When enabled, this property will render text on multiple lines within a
[TextButton](TextButton.md) element's space so that
[TextBounds](TextButton.md) will never exceed the
[GuiBase2d.AbsoluteSize](GuiBase2d.md) of the element. This is achieved by
breaking long lines of text into multiple lines.

Line breaks will prefer whitespace; should a long unbroken word exceed the
width of the element, that word will be broken into multiple lines.

If further line breaks would cause the vertical height of the text (the
**Y** component of [TextBounds](https://create.roblox.com/docs/reference/engine/classes/TextButton.md%29) to exceed the
vertical height of the element (the **Y** component of
[GuiBase2d.AbsoluteSize](https://create.roblox.com/docs/reference/engine/classes/GuiBase2d.md%29), then that line will not be rendered at
all.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextXAlignment

Determines the horizontal alignment of rendered text.


This property determines the horizontal alignment of text rendered within
the object's space. It is used in conjunction with
[TextYAlignment](TextButton.md) to fully determine text
alignment on both axes.

Note that this property won't affect the read-only properties
[TextBounds](TextButton.md) and
[TextFits](TextButton.md).


**Type:** TextXAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### TextButton.TextYAlignment

Determines the vertical alignment of rendered text.


This property determines the vertical alignment of text rendered within
the object's space. It is used in conjunction with
[TextXAlignment](TextButton.md) to fully determine text
alignment on both axes.

Note that this property won't affect the read-only properties
[TextBounds](TextButton.md) and
[TextFits](TextButton.md).


**Type:** TextYAlignment

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Text

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textbutton) — 21 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
