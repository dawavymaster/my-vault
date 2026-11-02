---
title: MDN — `pow()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/pow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c1e9d6109299d9c815fa53504ba5a31666dd58d05d1ec93ddf848de6e6bfacf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — `pow()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`exp()` CSS function](Web-CSS-Reference-Values-exp--8d9ba07c95.md) · [`hypot()` CSS function](Web-CSS-Reference-Values-hypot--18a6d81c57.md) · [`log()` CSS function](Web-CSS-Reference-Values-log--cc677d6942.md) · [`<number>` CSS type](Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/pow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/pow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/pow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.pow`

## Reference text

The **`pow()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is an exponential function that returns the value of a base raised to the power of a number.

The [exp](Web-CSS-Reference-Values-exp--8d9ba07c95.md) function is a special case of `pow()` where the value of the base is the mathematical constant [e](https://en.wikipedia.org/wiki/E_(mathematical_constant)).

## Syntax

```css
/* A <number> value */
width: calc(10px * pow(5, 2)); /* 10px * 25 = 250px */
width: calc(10px * pow(5, 3)); /* 10px * 125 = 1250px */
width: calc(10px * pow(2, 10)); /* 10px * 1024 = 10240px */
```

### Parameters

The `pow(base, number)` function accepts two comma-separated values as its parameters.

- `base`
  - : A calculation that resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), representing the base.
- `number`
  - : A calculation that resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), representing the exponent.

### Return value

Returns a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) representing base<sup>number</sup>, that is, `base` raised to the power of `number`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/pow)

## Examples

### Scale headings by fixed ratio

The `pow()` function can be useful for strategies like CSS Modular Scale, which relates all the font-sizes on a page to each other by a fixed ratio.

#### HTML

```html
<h1>Heading 1</h1>
<h2>Heading 2</h2>
<h3>Heading 3</h3>
<h4>Heading 4</h4>
<h5>Heading 5</h5>
<h6>Heading 6</h6>
```

#### CSS

```css
h1 {
  font-size: calc(1rem * pow(1.5, 4));
}
h2 {
  font-size: calc(1rem * pow(1.5, 3));
}
h3 {
  font-size: calc(1rem * pow(1.5, 2));
}
h4 {
  font-size: calc(1rem * pow(1.5, 1));
}
h5 {
  font-size: calc(1rem * pow(1.5, 0));
}
h6 {
  font-size: calc(1rem * pow(1.5, -1));
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/pow)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/pow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/pow)

## See also

- [sqrt](Web-CSS-Reference-Values-sqrt--3c45dac766.md)
- [hypot](Web-CSS-Reference-Values-hypot--18a6d81c57.md)
- [exp](Web-CSS-Reference-Values-exp--8d9ba07c95.md)
- [log](Web-CSS-Reference-Values-log--cc677d6942.md)
