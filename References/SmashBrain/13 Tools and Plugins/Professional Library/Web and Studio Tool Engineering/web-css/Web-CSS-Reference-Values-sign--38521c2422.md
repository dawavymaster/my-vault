---
title: MDN — `sign()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sign
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d904b77a1949779e93f19ec02fcc885a31d31e17225fd1758d530583375bb59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — `sign()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md) · [`background-position` CSS property](Web-CSS-Reference-Properties-background-position--996f99cb33.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`abs()` CSS function](Web-CSS-Reference-Values-abs--3fb1fd84a2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sign) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/sign/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/sign/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.sign`

## Reference text

The **`sign()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) contains one calculation, and returns `-1` if the numeric value of the argument is negative, `+1` if the numeric value of the argument is positive, `0⁺` if the numeric value of the argument is 0⁺, and `0⁻` if the numeric value of the argument is 0⁻.

> [!NOTE]
> While [abs](Web-CSS-Reference-Values-abs--3fb1fd84a2.md) returns the absolute value of the argument, `sign()` returns the sign of the argument.

## Syntax

```css
/* property: sign( expression ) */
top: sign(20vh - 100px);
```

### Parameters

The `sign(x)` function accepts only one value as its parameter.

- `x`
  - : A calculation which resolves to a number.

### Return value

A number representing the sign of `A`:

- If `x` is positive, returns `1`.
- If `x` is negative, returns `-1`.
- If `x` is positive zero, returns `0`.
- If `x` is negative zero, returns `-0`.
- Otherwise, returns `NaN`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sign)

## Examples

### Background image position

For example, in [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) positive percentages resolve to a negative length, and vice versa, if the background image is larger than the background area. Thus `sign(10%)` might return `1` or `-1`, depending on how the percentage is resolved! (Or even `0`, if it's resolved against a zero length.)

```css
div {
  background-position: calc(sign(10%) * 1px);
}
```

### Position direction

Another use case is to control the [position](Web-CSS-Reference-Properties-position--eb23718820.md) of the element. Either a positive or a negative value.

```css
div {
  position: absolute;
  top: calc(100px * sign(var(--value)));
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sign)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sign)

## See also

- [abs](Web-CSS-Reference-Values-abs--3fb1fd84a2.md)
- [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md)
