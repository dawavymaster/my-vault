---
title: MDN — word-spacing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/word-spacing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a86b4b8966216e10fafb8d6302849251af49882d2d210edf6882b1a1d5fa677
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — word-spacing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`letter-spacing` CSS property](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md) · [`word-spacing` CSS property](../web-css/Web-CSS-Reference-Properties-word-spacing--59776ec869.md) · [`<length>` CSS type](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md) · [<tspan>](Web-SVG-Reference-Element-tspan--798788b2ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/word-spacing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/word-spacing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/word-spacing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.word-spacing`

## Reference text

The **`word-spacing`** attribute specifies spacing behavior between words.

If a [length](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) is provided without a unit identifier (e.g., an unqualified number such as 128), the browser processes the \<length> as a width value in the current user coordinate system.

If a \<length> is provided with one of the unit identifiers (e.g., .25em or 1%), then the browser converts the \<length> into a corresponding value in the current user coordinate system.

> [!NOTE]
> As a presentation attribute, `word-spacing` also has a CSS property counterpart: [word-spacing](../web-css/Web-CSS-Reference-Properties-word-spacing--59776ec869.md). When both are specified, the CSS property takes priority.

## Elements

You can use this attribute with the following SVG elements:

- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>normal</code> | [length](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md)</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">Default values</th>
      <td><code>normal</code></td>
    </tr>
  </tbody>
</table>

For a description of the values, please refer to the [CSS `letter-spacing`](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md) property.

## Examples

This example includes two [text](Web-SVG-Reference-Element-text--d3ea856586.md) elements with different `word-spacing` values.

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 250 50" xmlns="http://www.w3.org/2000/svg">
  <text y="20" word-spacing="4">Bigger spacing between words</text>
  <text x="0" y="40" word-spacing="-0.5">Smaller spacing between words</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/word-spacing)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/word-spacing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/word-spacing)

## See also

- CSS [word-spacing](../web-css/Web-CSS-Reference-Properties-word-spacing--59776ec869.md) property
