---
title: MDN — SVGTextContentElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 117e3ed518ee781e9753e2cfa6f54b225f51269a61ae2a6c8957ef5a8c14712f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 332
---

# MDN — SVGTextContentElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [SVGTextPathElement](Web-API-SVGTextPathElement--e6dd1724f3.md) · [textLength](../web-svg/Web-SVG-Reference-Attribute-textLength--3965666c49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextcontentelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextcontentelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGTextContentElement`

## Reference text

The **`SVGTextContentElement`** interface is implemented by elements that support rendering child text content. It is inherited by various text-related interfaces, such as [SVGTextElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextElement), [SVGTSpanElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTSpanElement), and [SVGTextPathElement](Web-API-SVGTextPathElement--e6dd1724f3.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement)

## Instance properties

_This interface also inherits properties from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

- [SVGTextContentElement.textLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/textLength) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) reflecting the [textLength](../web-svg/Web-SVG-Reference-Attribute-textLength--3965666c49.md) attribute of the given element.
- [SVGTextContentElement.lengthAdjust](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/lengthAdjust) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) reflecting the [lengthAdjust](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/lengthAdjust) attribute of the given element. The numeric type values represent one of the `LENGTHADJUST_*` constant values.

## Instance methods

_This interface also inherits methods from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

- [SVGTextContentElement.getNumberOfChars()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getNumberOfChars)
  - : Returns a long representing the total number of addressable characters available for rendering within the current element, regardless of whether they will be rendered.
- [SVGTextContentElement.getComputedTextLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getComputedTextLength)
  - : Returns a float representing the computed length for the text within the element.
- [SVGTextContentElement.getSubStringLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getSubStringLength)
  - : Returns a float representing the computed length of the formatted text advance distance for a substring of text within the element. Note that this method only accounts for the widths of the glyphs in the substring and any extra spacing inserted by the CSS 'letter-spacing' and 'word-spacing' properties. Visual spacing adjustments made by the 'x' attribute is ignored.
- [SVGTextContentElement.getStartPositionOfChar()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getStartPositionOfChar)
  - : Returns a [DOMPoint](Web-API-DOMPoint--d32220380e.md) representing the position of a typographic character after text layout has been performed.
- [SVGTextContentElement.getEndPositionOfChar()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getEndPositionOfChar)
  - : Returns a [DOMPoint](Web-API-DOMPoint--d32220380e.md) representing the trailing position of a typographic character after text layout has been performed.
- [SVGTextContentElement.getExtentOfChar()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getExtentOfChar)
  - : Returns a [DOMRect](Web-API-DOMRect--644afed58e.md) representing the computed tight bounding box of the glyph cell that corresponds to a given typographic character.
- [SVGTextContentElement.getRotationOfChar()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getRotationOfChar)
  - : Returns a float representing the rotation of typographic character.
- [SVGTextContentElement.getCharNumAtPosition()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/getCharNumAtPosition)
  - : Returns a long representing the character which caused a text glyph to be rendered at a given position in the coordinate system. Because the relationship between characters and glyphs is not one-to-one, only the first character of the relevant typographic character is returned.
- [SVGTextContentElement.selectSubString()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement/selectSubString) *[deprecated]*
  - : Selects text within the element.

## Static properties

- `LENGTHADJUST_UNKNOWN` (0)
  - : The type is not one of predefined types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `LENGTHADJUST_SPACING` (1)
  - : Corresponds to the value `spacing`.
- `LENGTHADJUST_SPACINGANDGLYPHS` (2)
  - : Corresponds to the value `spacingAndGlyphs`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextContentElement)
