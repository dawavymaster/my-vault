---
title: MDN — clip-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-rule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c378e8de708bfb01b102eaf085918efb436c11524ebd4884b2fdec3d090db215
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — clip-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`clip-rule` CSS property](../web-css/Web-CSS-Reference-Properties-clip-rule--608734456b.md) · [fill-rule](Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) · [<clipPath>](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-rule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/clip-rule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/clip-rule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.clip-rule`

## Reference text

The `clip-rule` attribute only applies to graphics elements that are contained within a [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md) element. The `clip-rule` attribute basically works as the [fill-rule](Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) attribute, except that it applies to [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md) definitions.

> [!NOTE]
> As a presentation attribute, `clip-rule` also has a CSS property counterpart: [clip-rule](../web-css/Web-CSS-Reference-Properties-clip-rule--608734456b.md). When both are specified, the CSS property takes priority.

The following fragment of code will cause an evenodd clipping rule to be applied to the clipping path because `clip-rule` is specified on the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element that defines the clipping shape:

```html
<g>
  <clipPath id="MyClip">
    <path d="..." clip-rule="evenodd" />
  </clipPath>
  <rect clip-path="url(#MyClip)" ... />
</g>
```

whereas the following fragment of code will not cause an evenodd clipping rule to be applied because the `clip-rule` is specified on the referencing element, not on the object defining the clipping shape:

```html
<g>
  <clipPath id="MyClip">
    <path d="..." />
  </clipPath>
  <rect clip-path="url(#MyClip)" clip-rule="evenodd" ... />
</g>
```

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>nonzero | evenodd | inherit</td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>nonzero</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- nonzero
  - : See description of [fill-rule](Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) property.
- evenodd
  - : See description of [fill-rule](Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) property.

## Example

```html
<svg width="100" viewBox="0 0 100 90" xmlns="http://www.w3.org/2000/svg">
  <!-- Define star path -->
  <defs>
    <path d="M50,0 21,90 98,35 2,35 79,90z" id="star" />
  </defs>

  <!-- Left: evenodd -->
  <clipPath id="emptyStar">
    <use href="#star" clip-rule="evenodd" />
  </clipPath>
  <rect clip-path="url(#emptyStar)" width="50" height="90" fill="blue" />

  <!-- Right: nonzero -->
  <clipPath id="filledStar">
    <use href="#star" clip-rule="nonzero" />
  </clipPath>
  <rect clip-path="url(#filledStar)" width="50" height="90" x="50" fill="red" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-rule)

## Elements

The following elements can use the `clip-rule` attribute, but only if they are inside a [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md) element.

- [Graphics elements](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element#graphics_elements)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-rule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/clip-rule)

## See also

- [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)
- CSS [clip-rule](../web-css/Web-CSS-Reference-Properties-clip-rule--608734456b.md) property
