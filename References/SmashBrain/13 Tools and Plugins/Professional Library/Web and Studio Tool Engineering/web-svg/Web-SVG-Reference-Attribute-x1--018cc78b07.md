---
title: MDN — x1
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/x1
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 158a7eb32a024ea61edf04fd5c48d16970cbb5b5a4218c75383a766371912365
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — x1

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [gradientUnits](Web-SVG-Reference-Attribute-gradientUnits--dbaeefe62e.md) · [x](Web-SVG-Reference-Attribute-x--a348685381.md) · [<line>](Web-SVG-Reference-Element-line--47945d4044.md) · [<linearGradient>](Web-SVG-Reference-Element-linearGradient--b644dd0828.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/x1) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/x1/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/x1/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `['svg.elements.line.x1', 'svg.elements.linearGradient.x1']`

## Reference text

The **`x1`** attribute is used to specify the first x-coordinate for drawing an SVG element that requires more than one coordinate. Elements that only need one coordinate use the [x](Web-SVG-Reference-Attribute-x--a348685381.md) attribute instead.

## Elements

You can use this attribute with the SVG elements described in the sections below.

### `<line>`

For [line](Web-SVG-Reference-Element-line--47945d4044.md), `x1` defines the x coordinate of the starting point of the line.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;length></a
          ></strong
        >
        |
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;percentage></a
          ></strong
        >
        |
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;number></a
          ></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 10 10" xmlns="http://www.w3.org/2000/svg">
  <line x1="1" x2="5" y1="1" y2="9" stroke="red" />
  <line x1="5" x2="5" y1="1" y2="9" stroke="green" />
  <line x1="9" x2="5" y1="1" y2="9" stroke="blue" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/x1)

### `<linearGradient>`

For [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md), `x1` defines the x coordinate of the starting point of the _gradient vector_ used to map the gradient stop values. The exact behavior of this attribute is influenced by the [gradientUnits](Web-SVG-Reference-Attribute-gradientUnits--dbaeefe62e.md) attributes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;length></a
          ></strong
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>0%</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 20 10" xmlns="http://www.w3.org/2000/svg">
  <!--
  By default the gradient vector start at the left
  bounding limit of the shape it is applied to
  -->
  <linearGradient x1="0%" id="g0">
    <stop offset="0" stop-color="black" />
    <stop offset="100%" stop-color="red" />
  </linearGradient>

  <rect x="1" y="1" width="8" height="8" fill="url(#g0)" />

  <!--
  Here the gradient vector start at 80% of the left
  bounding limit of the shape it is applied to
  -->
  <linearGradient x1="80%" id="g1">
    <stop offset="0" stop-color="black" />
    <stop offset="100%" stop-color="red" />
  </linearGradient>

  <rect x="11" y="1" width="8" height="8" fill="url(#g1)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/x1)

## Examples

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 25 25" xmlns="http://www.w3.org/2000/svg">
  <line x1="2" x2="22" y1="5" y2="20" stroke="red" />
  <line x1="12" x2="22" y1="5" y2="20" stroke="green" />
  <line x1="22" x2="22" y1="5" y2="20" stroke="blue" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/x1)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/x1)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/x1)
