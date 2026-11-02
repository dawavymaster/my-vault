---
title: MDN — text-anchor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-anchor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb49cda7dec8d809e2a79afd4a985e87f7e20f49526bf36bb21baff9a45f4596
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 525
---

# MDN — text-anchor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`direction` CSS property](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`text-align` CSS property](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) · [`text-anchor` CSS property](../web-css/Web-CSS-Reference-Properties-text-anchor--415157a77f.md) · [x](Web-SVG-Reference-Attribute-x--a348685381.md) · [y](Web-SVG-Reference-Attribute-y--3af3269b37.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-anchor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-anchor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-anchor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.text-anchor`

## Reference text

The **`text-anchor`** attribute is used to align (start-, middle- or end-alignment) a string of pre-formatted text or auto-wrapped text where the wrapping area is determined from the [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) property relative to a given point.

This attribute is not applicable to other types of auto-wrapped text. For those cases you should use [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md). For multi-line text, the alignment takes place for each line.

The `text-anchor` attribute is applied to each individual text chunk within a given [text](Web-SVG-Reference-Element-text--d3ea856586.md) element. Each text chunk has an initial current text position, which represents the point in the user coordinate system resulting from (depending on context) application of the [x](Web-SVG-Reference-Attribute-x--a348685381.md) and [y](Web-SVG-Reference-Attribute-y--3af3269b37.md) attributes on the `<text>` element, any `x` or `y` attribute values on a [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md) element assigned explicitly to the first rendered character in a text chunk, or determination of the initial current text position for a [textPath](Web-SVG-Reference-Element-textPath--757425084c.md) element.

> [!NOTE]
> As a presentation attribute, `text-anchor` also has a CSS property counterpart: [text-anchor](../web-css/Web-CSS-Reference-Properties-text-anchor--415157a77f.md). When both are specified, the CSS property takes priority.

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
<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
  <!-- Materialization of anchors -->
  <path
    d="M60,15 L60,110 M30,40 L90,40 M30,75 L90,75 M30,110 L90,110"
    stroke="grey" />

  <!-- Anchors in action -->
  <text text-anchor="start" x="60" y="40">A</text>
  <text text-anchor="middle" x="60" y="75">A</text>
  <text text-anchor="end" x="60" y="110">A</text>

  <!-- Materialization of anchors -->
  <circle cx="60" cy="40" r="3" fill="red" />
  <circle cx="60" cy="75" r="3" fill="red" />
  <circle cx="60" cy="110" r="3" fill="red" />

  <style>
    <![CDATA[
      text {
        font: bold 36px Verdana, Helvetica, Arial, sans-serif;
      }
      ]]>
  </style>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-anchor)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Default value</th>
      <td><code>start</code></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td><code>start</code> | <code>middle</code> | <code>end</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>discrete</td>
    </tr>
  </tbody>
</table>

- `start`
  - : The rendered characters are aligned such that the start of the text string is at the initial current text position. For an element with a [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) property value of `ltr` (typical for most European languages), the left side of the text is rendered at the initial text position. For an element with a direction property value of `rtl` (typical for Arabic and Hebrew), the right side of the text is rendered at the initial text position. For an element with a vertical primary text direction (often typical for Asian text), the top side of the text is rendered at the initial text position.
- `middle`
  - : The rendered characters are aligned such that the middle of the text string is at the current text position. (For text on a path, conceptually the text string is first laid out in a straight line. The midpoint between the start of the text string and the end of the text string is determined. Then, the text string is mapped onto the path with this midpoint placed at the current text position.)
- `end`
  - : The rendered characters are shifted such that the end of the resulting rendered text (final current text position before applying the `text-anchor` property) is at the initial current text position. For an element with a `direction` property value of `ltr` (typical for most European languages), the right side of the text is rendered at the initial text position. For an element with a `direction` property value of `rtl` (typical for Arabic and Hebrew), the left side of the text is rendered at the initial text position. For an element with a vertical primary text direction (often typical for Asian text), the bottom of the text is rendered at the initial text position.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-anchor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-anchor)

## See also

- SVG [text](Web-SVG-Reference-Element-text--d3ea856586.md) element
- CSS [text-anchor](../web-css/Web-CSS-Reference-Properties-text-anchor--415157a77f.md) property
