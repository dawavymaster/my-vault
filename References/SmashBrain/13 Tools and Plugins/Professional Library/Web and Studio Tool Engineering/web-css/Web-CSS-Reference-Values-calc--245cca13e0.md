---
title: MDN — `calc()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7f484ef59d4c98786384bd8fc0eaf29d694ba7c16b346fc7c205a5e42f7400c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1228
---

# MDN — `calc()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intrinsic size](../glossary/Glossary-Intrinsic_Size--27e9e83334.md) · [Basic math in JavaScript — numbers and operators](../learn_web_development/Learn_web_development-Core-Scripting-Math--3066a47384.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) · [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/calc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/calc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.calc`

## Reference text

The **`calc()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) lets you perform calculations when specifying CSS property values. It can be used with [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md), [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md), [angle](Web-CSS-Reference-Values-angle--351b81e429.md), [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md), [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md), [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md), and [&lt;color-function&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) values.

[MDN InteractiveExample — CSS Demo: calc()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc)

```css interactive-example-choice
width: calc(10px + 100px);
```

```css interactive-example-choice
width: calc(100% - 30px);
```

```css interactive-example-choice
width: calc(2em * 5);
```

```css interactive-example-choice
width: calc(var(--variable-width) + 20px);
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">Change my width.</div>
</section>
```

```css interactive-example
:root {
  --variable-width: 100px;
}

#example-element {
  border: 10px solid black;
  padding: 10px;
}
```

## Syntax

```css
/* calc(expression) */
calc(100% - 80px)

/* Expression with a CSS function */
calc(100px * sin(pi / 2))

/* Expression containing a variable */
calc(var(--hue) + 180)

/* Expression with color channels in relative colors */
lch(from aquamarine l c calc(h + 180))
```

The `calc()` function takes a single expression as its parameter, and the expression's result is used as the value for a CSS property. In this expression, the [operands](https://developer.mozilla.org/en-US/docs/Glossary/operand) can be combined using the [operators](https://developer.mozilla.org/en-US/docs/Glossary/operator) listed below. When the expression contains multiple operands, `calc()` uses the standard [operator precedence rules](../learn_web_development/Learn_web_development-Core-Scripting-Math--3066a47384.md):

- `+`
  - : Adds the specified operands.
- `-`
  - : Subtracts the second operand from the first operand.
- `*`
  - : Multiplies the specified operands.
- `/`
  - : Divides the left-side operand (dividend) by the right-side operand (divisor).

All operands, except those of type [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), must be suffixed with an appropriate unit string, such as `px`, `em`, or `%`. You can use a different unit with each operand in your expression. You may also use parentheses to establish computation order when needed.

## Description

There are a few points to note about `calc()`, which are detailed in the sections below.

### Resulting values

The `calc()` function must stand in place of a full CSS value of one of the following types:

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)
- [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
- [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md)
- [&lt;flex&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/flex_value)
- [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
- One of the mixed types like [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)

`calc()` cannot only replace the numeric part of percentage values, length values, etc., without also replacing the unit after it. For example, `calc(100 / 4)%` is invalid, while `calc(100% / 4)` is valid.

The resulting value of `calc()` must be compatible with the context in which it is used. For example, `margin: calc(1px + 2px)` is valid, but `margin: calc(1 + 2)` is not: it is equivalent to specifying `margin: 3`, which results in the property being ignored.

When an [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) is expected, the `calc()` expression can also evaluate to a `<number>`, which gets rounded to the nearest integer. So, `calc(1.4)` will result in a value of `1`. If the fractional part of the value is exactly `0.5`, the value is rounded towards positive infinity. For example, `calc(1.5)` will result in a value of `2`, while `calc(-1.5)` will round to `-1`.

`calc()` performs floating point math following the IEEE-754 standard, which results in some considerations concerning the `infinity` and `NaN` values. For more details on how constants are serialized, see the [calc-keyword](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md) page.

### Input considerations

- `calc()` cannot perform calculations on [intrinsic size values](../glossary/Glossary-Intrinsic_Size--27e9e83334.md) such as [auto](https://developer.mozilla.org/en-US/docs/Web/CSS/width#auto) and [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md). Use the [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md) function instead.
- The `*` and `/` operators do not require whitespace, but adding it for consistency is recommended.
- It is permitted to nest `calc()` functions, in which case, the inner ones are treated as simple parentheses.
- Math expressions involving percentages for widths and heights on table columns, table column groups, table rows, table row groups, and table cells in both auto and fixed layout tables _may_ be treated as if `auto` is specified.
- See [&lt;calc-sum&gt;](Web-CSS-Reference-Values-calc-sum--25902bb9a4.md) for more information on the syntax of `+` and `-` expressions.

### CSS typed arithmetic

When using `calc()` to multiply values, using the `*` operator, only one value can contain a unit. Calculations like `200px * 4px` are not supported as 800px<sup>2</sup> is meaningless in CSS.

Inversely, `200px / 4px` resolves to `50`, which does make sense in CSS. Therefore, when using the `calc()` function to divide numbers, using the `/` operator, [supporting browsers](#browser_compatibility) allow units on both sides of the operand, provided they are of the same data type. For example, `100vw / 1px` is valid and results in a unitless value.

The quotient can then be used in the values of properties or functions that accept a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) as a value or parameter, or converted into a different data type by multiplying it by a typed value.

For a full explanation of typed arithmetic in CSS, along with examples, see [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md).

### Support for computing color channels in relative colors

The `calc()` function can be used to manipulate color channels directly within the context of [relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md). This allows for dynamic adjustments of color channels in color models such as [`rgb()`](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md), [`hsl()`](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md), and [`lch()`](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md).

The relative color syntax defines several color-channel keywords, each of which represents the value of the color channel as a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) (see [Channel values resolve to `<number>` values](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) for more information). The `calc()` function can use these color-channel keywords to perform dynamic adjustments on the color channels, for example, `calc(r + 10)`.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc)

## Accessibility

When `calc()` is used for controlling text size, be sure that one of the values includes a [relative length unit](Web-CSS-Reference-Values-length--3aea6e399e.md), for example:

```css
h1 {
  font-size: calc(1.5rem + 3vw);
}
```

This ensures that text size will scale if the page is zoomed.

- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.4: Resize Text | WAI | W3C](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)

## Examples

### Positioning an object on screen with a margin

`calc()` enables positioning an object with a set margin. In this example, the CSS creates a banner that stretches across the window, with a 40-pixel gap between both sides of the banner and the edges of the window:

```css
.banner {
  position: absolute;
  left: 40px;
  width: calc(100% - 80px);
  border: solid black 1px;
  box-shadow: 1px 2px;
  background-color: yellow;
  padding: 6px;
  text-align: center;
  box-sizing: border-box;
}
```

```html
<div class="banner">This is a banner!</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc)

### Automatically sizing form fields to fit their container

Another use case for `calc()` is to help ensure that form fields fit in the available space, without extruding past the edge of their container while maintaining an appropriate margin.

Let's look at some CSS:

```css
input {
  padding: 2px;
  display: block;
  width: calc(100% - 1em);
}

#form-box {
  width: calc(100% / 6);
  border: 1px solid black;
  padding: 4px;
}
```

Here, the container is established to use 1/6 of the available window width. Then, to ensure that input fields retain an appropriate size, we use `calc()` again to establish that they should be the width of their container minus 1em. Then, the following HTML makes use of this CSS:

```html
<div id="form-box">
  <label for="misc">Type something:</label>
  <input type="text" id="misc" name="misc" />
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc)

### Nesting with CSS variables

You can use `calc()` with [CSS variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md). Consider the following code:

```css
.foo {
  --width-a: 100px;
  --width-b: calc(var(--width-a) / 2);
  --width-c: calc(var(--width-b) / 2);
  width: var(--width-c);
}
```

After all variables are expanded, `--width-c`'s value will be `calc(calc(100px / 2) / 2)`. When it's assigned to `.foo`'s width property, all inner `calc()` functions (no matter how deeply nested) will be flattened to just parentheses. Therefore, the `width` property's value will eventually be `calc((100px / 2) / 2)`, which equals `25px`. In short, a `calc()` inside of a `calc()` is identical to using parentheses.

### Adjusting color channels in relative colors

The `calc()` function can be used to adjust individual color channels in [relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) without the need for storing color channel values as variables.

In the example below, the first paragraph uses a [named-color](Web-CSS-Reference-Values-named-color--b3c5a26326.md).
In the paragraphs that follow, `calc()` is used with the [`rgb()`](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) and [`hsl()`](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) functions to adjust the values of each color channel relative to the original named color.

```html
<p class="original">Original text color in rebeccapurple</p>
<p class="increase-hue">Hue increased by 80</p>
<p class="increase-lightness">Lightness increased by 20</p>
<p class="decrease-lightness">Lightness decreased by 10</p>
```

```css hidden
p {
  font-family: monospace;
  font-size: 16px;
}
```

```css
.original {
  color: rebeccapurple;
}

.increase-hue {
  color: lch(from rebeccapurple l c calc(h + 80));
}

.increase-lightness {
  color: lch(from rebeccapurple calc(l + 20) c h);
}

.decrease-lightness {
  color: lch(from rebeccapurple calc(l - 10) c h);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc)

For another example of using the `calc()` function to derive relative colors, see the [Using math functions](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) section on the _Using relative colors_ page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/calc)

## See also

- [&lt;calc-sum&gt;](Web-CSS-Reference-Values-calc-sum--25902bb9a4.md)
- [&lt;calc-keyword&gt;](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md)
- [CSS functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
- [A Complete Guide to calc() in CSS](https://css-tricks.com/a-complete-guide-to-calc-in-css/) (CSS-Tricks)
