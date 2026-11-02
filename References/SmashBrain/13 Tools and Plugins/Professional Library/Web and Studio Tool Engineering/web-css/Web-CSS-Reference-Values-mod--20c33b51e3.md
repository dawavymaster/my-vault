---
title: MDN — `mod()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/mod
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d90a06c429d2edce253d6963cea65ea3deb50f9251d6f1b6c261944c8bdd1d0f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 296
---

# MDN — `mod()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<angle>` CSS type](Web-CSS-Reference-Values-angle--351b81e429.md) · [`<frequency>` CSS type](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md) · [`<number>` CSS type](Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/mod) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/mod/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/mod/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.mod`

## Reference text

The **`mod()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) returns a modulus left over when the first parameter is divided by the second parameter, similar to the JavaScript [remainder operator (`%`)](../web-javascript/Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md). The modulus is the value left over when one operand, the dividend, is divided by a second operand, the divisor. It always takes the sign of the divisor.

The calculation is `a - (Math.floor(a / b) * b)`. For example, the CSS `mod(21, -4)` function returns the remainder of `-3`. The full calculation is `21 - (Math.floor(21 / -4) * -4)`. When dividing `21` by `-4`, the result is `-5.25`. This is floored to `-6`. Multiplying `-6` by `-4` is `24`. Subtracting this `24` from the original `21`, the remainder is -3.

## Syntax

```css
/* Unitless <number> */
line-height: mod(7, 2); /* 1 */
line-height: mod(14, 5); /* 4 */
line-height: mod(3.5, 2); /* 1.5 */

/* Unit based <percentage> and <dimension> */
margin: mod(15%, 2%); /* 1% */
margin: mod(18px, 4px); /* 2px */
margin: mod(19rem, 5rem); /* 4rem */
margin: mod(29vmin, 6vmin); /* 5vmin */
margin: mod(1000px, 29rem); /* 72px - if root font-size is 16px */

/* Negative/positive values */
rotate: mod(100deg, 30deg); /* 10deg */
rotate: mod(135deg, -90deg); /* -45deg */
rotate: mod(-70deg, 20deg); /* 10deg */
rotate: mod(-70deg, -15deg); /* -10deg */

/* Calculations */
scale: mod(10 * 2, 1.7); /* 1.3 */
rotate: mod(10turn, 18turn / 3); /* 4turn */
transition-duration: mod(20s / 2, 3000ms * 2); /* 4s */
```

### Parameters

The `mod(dividend, divisor)` function accepts two comma-separated values as its parameters. Both parameters must have the same type, [number](Web-CSS-Reference-Values-number--b3ba697ee0.md), [dimension](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dimension), or [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md), for the function to be valid. While the units in the two parameters don't need to be the same, they do need of the same dimension type, such as [length](Web-CSS-Reference-Values-length--3aea6e399e.md), [angle](Web-CSS-Reference-Values-angle--351b81e429.md), [time](Web-CSS-Reference-Values-time--1949f1bf15.md), or [frequency](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) to be valid.

- `dividend`
  - : A calculation that resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) representing the dividend.

- `divisor`
  - : A calculation that resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) representing the divisor.

### Return value

Returns a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) (corresponds to the parameters' type) representing the modulus, that is, the operation left over.

- If `divisor` is `0`, the result is `NaN`.
- If `dividend` is `infinite`, the result is `NaN`.
- If `divisor` is positive the result is positive (`0⁺`), and if `divisor` is negative the result is negative (`0⁻`).

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/mod)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/mod)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/mod)

## See also

- [round](Web-CSS-Reference-Values-round--f2a8f9a672.md)
- [rem](Web-CSS-Reference-Values-rem--e21cb9efe7.md)
