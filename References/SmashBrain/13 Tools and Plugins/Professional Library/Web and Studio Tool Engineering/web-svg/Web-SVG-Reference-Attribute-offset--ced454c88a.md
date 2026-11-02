---
title: MDN — offset
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/offset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 22fca9f33b4dbf68eab46850d141d6b43ede66f9c09838d7c91a4f60a3af1825
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — offset

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<feComponentTransfer>](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/offset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/offset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/offset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.stop.offset`

## Reference text

The **`offset`** attribute defines where a gradient stop is placed along a gradient vector, or the offset value used in a component transfer function.

- On a [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) element, it indicates the position of a gradient color along a linear gradient vector, or a fractional vector of the distance between the edge of a smaller/innermost circular shape and the edge of a larger/outermost circular shape.
- On component transfer function elements ([feFuncR](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncR), [feFuncG](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncG), [feFuncB](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncB), and [feFuncA](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncA)), it defines a constant added to the result of the `gamma` transfer function, while having no effect for other `type` values.

## Example

### Gradient stop offset

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 20 10" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="linear-gradient">
      <stop offset="6%" stop-color="black" />
      <stop offset="70%" stop-color="grey" />
    </linearGradient>
    <radialGradient id="radial-gradient">
      <stop offset="0%" stop-color="gold" />
      <stop offset="95%" stop-color="grey" />
    </radialGradient>
  </defs>
  <circle cx="5" cy="5" r="4" fill="url('#linear-gradient')" />
  <circle cx="15" cy="5" r="4" fill="url('#radial-gradient')" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/offset)

### Component transfer offset

```html
<svg viewBox="0 0 200 40" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <filter id="gamma-filter">
      <feComponentTransfer>
        <feFuncR type="gamma" amplitude="2" exponent="3" offset="0.2" />
        <feFuncG type="gamma" amplitude="2" exponent="3" offset="0.3" />
        <feFuncB type="gamma" amplitude="2" exponent="3" offset="0.5" />
      </feComponentTransfer>
    </filter>
  </defs>
  <text x="60" y="25" filter="url(#gamma-filter)">GammaFunc</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/offset)

## Usage notes

### Stop

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>number</code> | <code>percentage</code>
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

### Component transfer functions

> [!NOTE]
> Only applies when `type` is set to `gamma`, ignored for `identity`, `table`, `discrete`, and `linear`.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>number</code>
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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/offset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/offset)

## See also

- [stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feFuncR](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncR)
- [feFuncG](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncG)
- [feFuncB](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncB)
- [feFuncA](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncA)
