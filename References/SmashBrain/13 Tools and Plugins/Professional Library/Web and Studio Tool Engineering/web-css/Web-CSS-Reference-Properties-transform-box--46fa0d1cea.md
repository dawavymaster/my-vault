---
title: MDN — `transform-box` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 155a39fe2f2016529a6967d90d9a195a005c6bd18af7174c719c5c68489c32c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 317
---

# MDN — `transform-box` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG](../glossary/Glossary-SVG--c3ad06a176.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md) · [`transform` CSS property](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) · [`transform-origin` CSS property](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) · [`<table>` HTML table element](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transform-box/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transform-box/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.transform-box`

## Reference text

The **`transform-box`** [CSS](Web-CSS--2f6ea8623d.md) property defines the layout box to which the [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md), individual transform properties [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate), [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale), and [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate), and [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) properties relate.

## Syntax

```css
/* Keyword values */
transform-box: content-box;
transform-box: border-box;
transform-box: fill-box;
transform-box: stroke-box;
transform-box: view-box;

/* Global values */
transform-box: inherit;
transform-box: initial;
transform-box: revert;
transform-box: revert-layer;
transform-box: unset;
```

The `transform-box` property is specified as one of the keyword values listed below.

### Values

- `content-box`
  - : The content box is used as the reference box. The reference box of a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) is the border box of its [table wrapper box](https://developer.mozilla.org/en-US/docs/Glossary/Table_Wrapper_Box), not its table box.
- `border-box`
  - : The border box is used as the reference box. The reference box of a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) is the border box of its [table wrapper box](https://developer.mozilla.org/en-US/docs/Glossary/Table_Wrapper_Box), not its table box.
- `fill-box`
  - : The object bounding box is used as the reference box. For elements with associated CSS layout box, acts as `content-box`.
- `stroke-box`
  - : The stroke bounding box is used as the reference box. For elements with associated CSS layout box, acts as `border-box`.
- `view-box`
  - : The nearest [SVG](../glossary/Glossary-SVG--c3ad06a176.md) viewport is used as the reference box. If a [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute is specified for the SVG viewport creating element, the reference box is positioned at the origin of the coordinate system established by the `viewBox` attribute, and the dimension of the reference box is set to the width and height values of the `viewBox` attribute. For elements with associated CSS layout box, acts as `border-box`.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box)

## Examples

### SVG transform-origin scoping

In this example we have an SVG:

```html
<svg id="svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 50 50">
  <g>
    <circle id="center" fill="red" r="1" transform="translate(25 25)" />
    <circle id="boxcenter" fill="blue" r=".5" transform="translate(15 15)" />
    <rect
      id="box"
      x="10"
      y="10"
      width="10"
      height="10"
      rx="1"
      ry="1"
      stroke="black"
      fill="none" />
  </g>
</svg>
```

In the CSS we have an animation that uses a transform to rotate the rectangle infinitely. `transform-box: fill-box` is used to make the `transform-origin` the center of the bounding box, so the rectangle spins in place. Without it, the transform origin is the center of the SVG canvas, and so you get a very different effect.

```css
svg {
  width: 80vh;
  border: 1px solid #d9d9d9;
  position: absolute;
  margin: auto;
  inset: 0;
}

#box {
  transform-origin: 50% 50%; /* anything other than `0 0` to see the effect */
  transform-box: fill-box;
  animation: rotate-box 3s linear infinite;
}

@keyframes rotate-box {
  to {
    transform: rotate(360deg);
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box)

## See also

- [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md)
- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md), [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md)
- Individual transform properties:
  - [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate)
  - [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale)
  - [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)
