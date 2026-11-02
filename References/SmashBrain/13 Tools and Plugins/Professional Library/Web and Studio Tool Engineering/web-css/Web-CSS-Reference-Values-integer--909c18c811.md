---
title: MDN — `<integer>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/integer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c11d9fc849fe4b379215c8543c745baa292c73d79134ceeaa3aabeb45f374e77
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — `<integer>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`range` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md) · [`column-count` CSS property](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) · [`counter-increment` CSS property](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) · [`grid-column` CSS property](Web-CSS-Reference-Properties-grid-column--82eff410d2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/integer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/integer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/integer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.integer`

## Reference text

The **`<integer>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) is a special type of [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) that represents a positive or negative whole number. Integers can be used in numerous CSS properties and descriptors, such as the [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md), [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md), [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md), [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md), and [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) properties and the [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md) descriptor.

## Syntax

The `<integer>` data type consists of one or several decimal digits, 0 through 9 inclusive, optionally preceded by a single `+` or `-` sign. There is no unit associated with integers.

> [!NOTE]
> There is no official range of valid `<integer>` values, and the specifications do not specify a range.

## Interpolation

When animated, values of the `<integer>` data type are [interpolated](../glossary/Glossary-Interpolation--ea50b2bff0.md) using discrete, whole steps. The calculation is done as if they were real, floating-point numbers; the discrete value is obtained using the [floor function](https://en.wikipedia.org/wiki/Floor_function). The speed of the interpolation is determined by the [easing function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) associated with the animation.

## Examples

### Valid integers

```plain example-good
12          Positive integer (without a leading + sign)
+123        Positive integer (with a leading + sign)
-456        Negative integer
0           Zero
+0          Zero, with a leading +
-0          Zero, with a leading -
```

### Invalid integers

```plain example-bad
12.0        This is a <number>, not an <integer>, though it represents an integer.
12.         Decimal points are not allowed.
+---12      Only one leading +/- is allowed.
ten         Letters are not allowed.
_5          Special characters are not allowed.
\35         Escaped Unicode characters are not allowed, even if they are an integer (here: 5).
\4E94       Non-arabic numerals are not allowed, even when escaped (here: the Japanese 5, 五).
3e4         Scientific notation is not allowed.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/integer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/integer)

## See also

- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
