---
title: MDN — text-overflow
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-overflow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e73634aa89bce59c6028e827e3b31f9184686e34d588905cf184e41ba1664f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — text-overflow

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`text-overflow` CSS property](../web-css/Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md) · [`white-space` CSS property](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-overflow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-overflow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-overflow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.text-overflow`

## Reference text

The SVG **`text-overflow`** attribute specifies how text content block elements render when text overflows line boxes. This can happen, for example, when the [white-space](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/white-space) attribute or CSS [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) property has the value `nowrap`. The property does not apply to pre-formatted text or text situated on a path.

In SVG, `text-overflow` has an effect if there is a validly specified wrapping area, regardless of the computed value of the [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property on the text content block element. The effect is purely visual: clipped text is not removed from the DOM, and any ellipsis, if presented, does not itself become part of the DOM. For all the DOM methods, it is as if `text-overflow` was not applied, and as if the wrapping area did not constrain the text.

> [!NOTE]
> As a presentation attribute, `text-overflow` also has a CSS property counterpart: [text-overflow](../web-css/Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md). When both are specified, the CSS property takes priority.

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>clip</code> | <code>ellipses</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>clip</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

- `clip`
  - : Any text that overflows the wrapping area is clipped. Characters may be partially rendered. This is the default value.
- `ellipsis`
  - : If the text to be rendered overflows the wrapping area, the text is clipped and an ellipsis is rendered such that it fits within the given area.

For more information, refer to the [CSS `text-overflow`](../web-css/Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-overflow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-overflow)

## See also

- CSS [text-overflow](../web-css/Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md) property
