---
title: MDN — direction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/direction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b63fb783f499183b4d89899903965749316ccda5dca0c6bef06be9ff2ad7283
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — direction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`direction` CSS property](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [text-anchor](Web-SVG-Reference-Attribute-text-anchor--b4d0699335.md) · [unicode-bidi](Web-SVG-Reference-Attribute-unicode-bidi--bcbc10537e.md) · [<svg>](Web-SVG-Reference-Element-svg--60b6fdde87.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/direction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/direction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/direction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.direction`

## Reference text

The **`direction`** attribute specifies the inline-base direction of a [text](Web-SVG-Reference-Element-text--d3ea856586.md) or [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md) element. It defines the start and end points of a line of text as used by the [text-anchor](Web-SVG-Reference-Attribute-text-anchor--b4d0699335.md) and [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) properties. It also may affect the direction in which characters are positioned if the [unicode-bidi](Web-SVG-Reference-Attribute-unicode-bidi--bcbc10537e.md) property's value is either `embed` or `bidi-override`.

It applies only to glyphs oriented perpendicular to the inline-base direction, which includes the usual case of horizontally-oriented Latin or Arabic text and the case of narrow-cell Latin or Arabic characters rotated 90 degrees clockwise relative to a top-to-bottom inline-base direction.

In many cases, the bidirectional Unicode algorithm produces the desired result automatically, so this attribute doesn't need to be specified in those cases. For other cases, such as when using right-to-left languages, it may be sufficient to add the `direction` attribute to the outermost [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md) element, and allow that direction to inherit to all text elements:

> [!NOTE]
> As a presentation attribute, `direction` also has a CSS property counterpart: [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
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
  viewBox="0 0 600 72"
  xmlns="http://www.w3.org/2000/svg"
  direction="rtl"
  lang="fa">
  <text x="300" y="50" text-anchor="middle" font-size="36">
    داستان SVG 1.1 SE طولا ني است.
  </text>
</svg>
```

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>ltr</code> | <code>rtl</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>ltr</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/direction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/direction)

## See also

- CSS [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) property
