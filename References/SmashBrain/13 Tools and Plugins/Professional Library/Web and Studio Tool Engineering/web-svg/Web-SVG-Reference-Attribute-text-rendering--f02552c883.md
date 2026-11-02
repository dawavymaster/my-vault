---
title: MDN — text-rendering
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-rendering
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff8bb46e7e4223988528e702c15a9ae343f736e65ca58025ebe052d17bd1e195
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — text-rendering

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`text-rendering` CSS property](../web-css/Web-CSS-Reference-Properties-text-rendering--4298df587c.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-rendering) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-rendering/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-rendering/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.text-rendering`

## Reference text

The **`text-rendering`** attribute provides hints to the renderer about what tradeoffs to make when rendering text.

> [!NOTE]
> As a presentation attribute, `text-rendering` also has a CSS property counterpart: [text-rendering](../web-css/Web-CSS-Reference-Properties-text-rendering--4298df587c.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [text](Web-SVG-Reference-Element-text--d3ea856586.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 140 40" xmlns="http://www.w3.org/2000/svg">
  <text y="15" text-rendering="geometricPrecision">Geometric precision</text>
  <text y="35" text-rendering="optimizeLegibility">Optimized legibility</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-rendering)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>auto</code> | <code>optimizeSpeed</code> |
        <code>optimizeLegibility</code> | <code>geometricPrecision</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>auto</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>discrete</td>
    </tr>
  </tbody>
</table>

- `auto`
  - : This value indicates that the user agent shall make appropriate tradeoffs to balance speed, legibility and geometric precision, but with legibility given more importance than speed and geometric precision.
- `optimizeSpeed`
  - : This value indicates that the user agent shall emphasize rendering speed over legibility and geometric precision. This option will sometimes cause some user agents to turn off text anti-aliasing.
- `optimizeLegibility`
  - : This value indicates that the user agent shall emphasize legibility over rendering speed and geometric precision. The user agent will often choose whether to apply anti-aliasing techniques, built-in font hinting or both to produce the most legible text.
- `geometricPrecision`
  - : This value indicates that the user agent shall emphasize geometric precision over legibility and rendering speed. This option will usually cause the user agent to suspend the use of hinting so that [glyph](https://developer.mozilla.org/en-US/docs/Glossary/glyph) outlines are drawn with comparable geometric precision to the rendering of path data.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-rendering)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-rendering)

## See also

- CSS [text-rendering](../web-css/Web-CSS-Reference-Properties-text-rendering--4298df587c.md) property
