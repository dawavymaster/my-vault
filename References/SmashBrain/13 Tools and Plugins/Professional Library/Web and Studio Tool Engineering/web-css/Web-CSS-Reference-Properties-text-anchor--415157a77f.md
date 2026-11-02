---
title: MDN — `text-anchor` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-anchor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 267695f33fe887b84fa7be4c20cc22db4ade9e8ef0683498826a51977c75d99a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 356
---

# MDN — `text-anchor` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`dominant-baseline` CSS property](Web-CSS-Reference-Properties-dominant-baseline--8f67246ee3.md) · [`text-align` CSS property](Web-CSS-Reference-Properties-text-align--b67fb403b7.md) · [dx](../web-svg/Web-SVG-Reference-Attribute-dx--a7f5bf0144.md) · [dy](../web-svg/Web-SVG-Reference-Attribute-dy--3956db6c44.md) · [text-anchor](../web-svg/Web-SVG-Reference-Attribute-text-anchor--b4d0699335.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-anchor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-anchor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-anchor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-anchor`

## Reference text

The **`text-anchor`** [CSS](Web-CSS--2f6ea8623d.md) property aligns a box containing a string of text where the wrapping area is determined from the [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) property, and the text is then placed relative to the anchor point of the element, which is defined using the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) and [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) (or [dx](../web-svg/Web-SVG-Reference-Attribute-dx--a7f5bf0144.md) and [dy](../web-svg/Web-SVG-Reference-Attribute-dy--3956db6c44.md)) attributes. If present, the value of the CSS property overrides any value of the element's [text-anchor](../web-svg/Web-SVG-Reference-Attribute-text-anchor--b4d0699335.md) attribute.

Each individual text fragment within an element is aligned independently; thus, a multi-line [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) element will have each line of text aligned as per the value of `text-anchor`. `text-anchor` values only have an effect on the [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md), [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md), and [tspan](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md) SVG elements. `text-anchor` does not apply to automatically wrapped text; for that, see [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md).

## Syntax

```css
text-anchor: start;
text-anchor: middle;
text-anchor: end;

/* Global values */
text-anchor: inherit;
text-anchor: initial;
text-anchor: revert;
text-anchor: revert-layer;
text-anchor: unset;
```

### Values

This property is specified as one of the following keyword values:

- `start`
  - : Aligns the text such that the inline start of the text string is aligned with the anchor point. This alignment is relative to the writing direction of the text; thus, for example, in right-to-left top-to-bottom writing, the text will be placed to the left of the anchor point. If the text's inline direction is vertical, as with many Asian languages, the top edge of the text is aligned with the anchor point.

- `middle`
  - : Aligns the text such that the center (middle) of the text string's inline box is aligned with the anchor point.

- `end`
  - : Aligns the text such that the inline end of the text string is aligned with the anchor point. This alignment is relative to the writing direction of the text; thus, for example, in right-to-left top-to-bottom writing, the text will be placed to the right of the anchor point. If the text's inline direction is vertical, as with many Asian languages, the bottom edge of the text is aligned with the anchor point.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-anchor)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-anchor)

## Example

Three `<text>` elements are given the same `x` position, but different values for `text-anchor`. A dashed red line is included to mark the x-axis position of all three anchor points.

```html
<svg
  viewBox="0 0 200 150"
  height="150"
  width="200"
  xmlns="http://www.w3.org/2000/svg">
  <line
    x1="100"
    y1="0"
    x2="100"
    y2="150"
    stroke="red"
    stroke-dasharray="10,5" />
  <text x="100" y="40">Anchored</text>
  <text x="100" y="80">Anchored</text>
  <text x="100" y="120">Anchored</text>
</svg>
```

```css hidden
text {
  font-size: 24px;
}
```

```css
text:nth-of-type(1) {
  text-anchor: start;
}
text:nth-of-type(2) {
  text-anchor: middle;
}
text:nth-of-type(3) {
  text-anchor: end;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-anchor)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-anchor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-anchor)

## See also

- [dominant-baseline](Web-CSS-Reference-Properties-dominant-baseline--8f67246ee3.md)
- SVG [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) element
- SVG [text-anchor](../web-svg/Web-SVG-Reference-Attribute-text-anchor--b4d0699335.md) attribute
