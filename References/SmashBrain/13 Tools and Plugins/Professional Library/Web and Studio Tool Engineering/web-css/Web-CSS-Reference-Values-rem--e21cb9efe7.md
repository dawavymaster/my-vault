---
title: MDN — `rem()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e29a5d0f696564c51a4e15b03d3a503e6433836d5bb113480a2b215ceccc50ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — `rem()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<angle>` CSS type](Web-CSS-Reference-Values-angle--351b81e429.md) · [`<frequency>` CSS type](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md) · [`mod()` CSS function](Web-CSS-Reference-Values-mod--20c33b51e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/rem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/rem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.rem`

## Reference text

The **`rem()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) returns a remainder left over when the first parameter is divided by the second parameter, similar to the JavaScript [remainder operator (`%`)](../web-javascript/Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md). The remainder is the value left over when one operand, the dividend, is divided by a second operand, the divisor. It always takes the sign of the dividend.

> [!NOTE]
> To read about the unit `rem`, see the [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) page.

For example, the CSS `rem(27, 5)` function returns the remainder of `2`. When dividing 27 by 5, the result is 5 with a remainder of 2. The full calculation is `27 / 5 = 5 * 5 + 2`.

## Syntax

```css
/* Unitless <number> */
line-height: rem(21, 2); /* 1 */
line-height: rem(14, 5); /* 4 */
line-height: rem(5.5, 2); /* 1.5 */

/* Unit based <percentage> and <dimension> */
margin: rem(14%, 3%); /* 2% */
margin: rem(18px, 5px); /* 3px */
margin: rem(10rem, 6rem); /* 4rem */
margin: rem(26vmin, 7vmin); /* 5vmin */
margin: rem(1000px, 29rem); /* 72px - if root font-size is 16px */

/* Negative/positive values */
rotate: rem(200deg, 30deg); /* 20deg */
rotate: rem(140deg, -90deg); /* 50deg */
rotate: rem(-90deg, 20deg); /* -10deg */
rotate: rem(-55deg, -15deg); /* -10deg */

/* Calculations */
scale: rem(10 * 2, 1.7); /* 1.3 */
rotate: rem(10turn, 18turn / 3); /* 4turn */
transition-duration: rem(20s / 2, 3000ms * 2); /* 4s */
```

### Parameters

The `rem(dividend, divisor)` function accepts two comma-separated values as its parameters. Both parameters must have the same type, [number](Web-CSS-Reference-Values-number--b3ba697ee0.md), [dimension](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dimension), or [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md), for the function to be valid. While the units in the two parameters don't need to be the same, they do need of the same dimension type, such as [length](Web-CSS-Reference-Values-length--3aea6e399e.md), [angle](Web-CSS-Reference-Values-angle--351b81e429.md), [time](Web-CSS-Reference-Values-time--1949f1bf15.md), or [frequency](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) to be valid.

- `dividend`
  - : A calculation that resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) representing the dividend.

- `divisor`
  - : A calculation that resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) representing the divisor.

### Return value

Returns a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) (corresponds to the parameters' type) representing the remainder, that is, the operation left over.

- If `divisor` is `0`, the result is `NaN`.
- If `dividend` is `infinite`, the result is `NaN`.
- If `dividend` is positive the result is positive (`0⁺`), and if `dividend` is negative the result is negative (`0⁻`).

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rem)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rem)

## See also

- [round](Web-CSS-Reference-Values-round--f2a8f9a672.md)
- [mod](Web-CSS-Reference-Values-mod--20c33b51e3.md)
- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
