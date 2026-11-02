---
title: MDN — overflow
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/overflow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 38136a766b237fe20a7fd766db83051dd56242721f3563a54a982a976ece7747
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — overflow

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<foreignObject>](Web-SVG-Reference-Element-foreignObject--fac76a5834.md) · [<image>](Web-SVG-Reference-Element-image--eaee3ac2cb.md) · [<marker>](Web-SVG-Reference-Element-marker--2d57f05807.md) · [<pattern>](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) · [<svg>](Web-SVG-Reference-Element-svg--60b6fdde87.md) · [<symbol>](Web-SVG-Reference-Element-symbol--144acb750d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/overflow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/overflow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/overflow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.overflow`

## Reference text

The **`overflow`** attribute sets what to do when an element's content is too big to fit in its block formatting context.

This attribute has the same parameter values and meaning as the CSS [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property, however, the following additional points apply:

- If it has a value of `visible`, the attribute has no effect (i.e., a clipping rectangle is not created).
- If the `overflow` property has the value `hidden` or `scroll`, a clip of the exact size of the SVG viewport is applied.
- When `scroll` is specified on an [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md) element, a scrollbar or panner is normally shown for the SVG viewport whether or not any of its content is clipped.
- Within SVG content, the value `auto` implies that all rendered content for child elements must be visible, either through a scrolling mechanism, or by rendering with no clip.

> [!NOTE]
> Although the initial value for overflow is `auto`, it is overwritten in the User Agent style sheet for the [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md) element when it is not the root element of a stand-alone document, the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) element, and the [marker](Web-SVG-Reference-Element-marker--2d57f05807.md) element to be hidden by default.

> [!NOTE]
> As a presentation attribute, `overflow` also has a CSS property counterpart: [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)
- [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md)
- [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md)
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
<svg viewBox="0 0 200 30" xmlns="http://www.w3.org/2000/svg" overflow="auto">
  <text y="20">
    This text is wider than the SVG, so there should be a scrollbar shown.
  </text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/overflow)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>visible</code> | <code>hidden</code> | <code>scroll</code> |
        <code>auto</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>visible</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

For a description of the values, please see the CSS [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/overflow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/overflow)

## See also

- CSS [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property
