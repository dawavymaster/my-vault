---
title: MDN — `<number>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/number
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09b7463285ad4860e0b448a59e3a4ccb73e4c37715fe7c5fc881a99297b1a082
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — `<number>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`<easing-function>` CSS type](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) · [`<integer>` CSS type](Web-CSS-Reference-Values-integer--909c18c811.md) · [`<ratio>` CSS type](Web-CSS-Reference-Values-ratio--554db1b43f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/number) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/number/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/number/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.number`

## Reference text

The **`<number>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a number, being either an integer, a number with a fractional component, or a base-ten exponent in scientific notation.

## Syntax

The syntax of `<number>` extends the syntax of [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md). A fractional value is represented by a `.` followed by one or more decimal digits, and may be appended to an integer. A `<number>` can also end with the letter `e` or `E` followed by an integer, which indicates a base-ten exponent in scientific notation. There is no unit associated with numbers.

As with integers, the first character of the number can be immediately preceded by - or + to indicate the number's sign: whether the number is positive or negative.

## Interpolation

When animated, values of the `<number>` CSS data type are interpolated as real, floating-point numbers. The speed of the interpolation is determined by the [easing function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) associated with the animation.

## Examples

### Valid numbers

```plain example-good
12          A raw <integer> is also a <number>.
4.01        Positive fraction
-456.8      Negative fraction
0.0         Zero
+0.0        Zero, with a leading +
-0.0        Zero, with a leading -
.60         Fractional number without a leading zero
10e3        Scientific notation
-3.4e-2     Complicated scientific notation
```

### Invalid numbers

```plain example-bad
12.         Decimal points must be followed by at least one digit.
+-12.2      Only one leading +/- is allowed.
12.1.1      Only one decimal point is allowed.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/number)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/number)

## See also

- [integer](Web-CSS-Reference-Values-integer--909c18c811.md)
- [ratio](Web-CSS-Reference-Values-ratio--554db1b43f.md)
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
