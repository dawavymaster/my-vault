---
title: MDN — font-size-adjust
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-size-adjust
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e3867d0617c3868607e14ed1564c86484009cca699eb1b05b52d723b10f8d1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — font-size-adjust

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`font-size-adjust` CSS property](../web-css/Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md) · [<tspan>](Web-SVG-Reference-Element-tspan--798788b2ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-size-adjust) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/font-size-adjust/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/font-size-adjust/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.font-size-adjust`

## Reference text

The `font-size-adjust` attribute allows authors to specify an aspect value for an element that will preserve the x-height of the first choice font in a substitute font.

> [!NOTE]
> As a presentation attribute, `font-size-adjust` also has a CSS property counterpart: [font-size-adjust](../web-css/Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg
  width="600"
  height="80"
  viewBox="0 0 500 80"
  xmlns="http://www.w3.org/2000/svg">
  <text y="20" font-family="Times, serif" font-size="10px">
    This text uses the Times font (10px), which is hard to read in small sizes.
  </text>
  <text y="40" font-family="Verdana, sans-serif" font-size="10px">
    This text uses the Verdana font (10px), which has relatively large lowercase
    letters.
  </text>
  <text
    y="60"
    font-family="Times, serif"
    font-size="10px"
    font-size-adjust="0.58">
    This is the 10px Times, but now adjusted to the same aspect ratio as the
    Verdana.
  </text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-size-adjust)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Default value</th>
      <td><code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td><code>none</code> | [number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `none`
  - : Choose the size of the font based only on the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) property.
- [&lt;number&gt;](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : Choose the size of the font so that its lowercase letters (as determined by the x-height of the font) are the specified number times the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md).

    The number specified should generally be the [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) (ratio of x-height to font size) of the first choice [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family). This means that the first-choice font, when available, will appear the same size in browsers, whether or not they support `font-size-adjust`.

    `0` yields text of zero height (hidden text).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-size-adjust)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-size-adjust)

## See also

- CSS [font-size-adjust](../web-css/Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md) property
