---
title: MDN — letter-spacing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/letter-spacing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00be685a51e58dad6b03b86ec1b6c0fbc636643d0d720fcb85a5674f4179a3de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — letter-spacing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`letter-spacing` CSS property](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md) · [`<length>` CSS type](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md) · [<tspan>](Web-SVG-Reference-Element-tspan--798788b2ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/letter-spacing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/letter-spacing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/letter-spacing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.letter-spacing`

## Reference text

The **`letter-spacing`** attribute controls spacing between text characters.

If the attribute value is a unitless number (like `128`), the browser processes it as a [length](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) in the current user coordinate system.

If the attribute value has a unit identifier, such as `.25em` or `1%`, then the browser converts the `<length>` into its corresponding value in the current user coordinate system.

> [!NOTE]
> As a presentation attribute, `letter-spacing` also has a CSS property counterpart: [letter-spacing](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Examples

### Controlling SVG letter spacing

```html
<svg viewBox="0 0 400 30" xmlns="http://www.w3.org/2000/svg">
  <text y="20" letter-spacing="2">Bigger letter-spacing</text>
  <text x="200" y="20" letter-spacing="-0.5">Smaller letter-spacing</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/letter-spacing)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>normal</code> | [length](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md)</td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>normal</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

For a description of the values, please refer to the [CSS `letter-spacing`](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/letter-spacing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/letter-spacing)

## See also

- CSS [letter-spacing](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md) property
