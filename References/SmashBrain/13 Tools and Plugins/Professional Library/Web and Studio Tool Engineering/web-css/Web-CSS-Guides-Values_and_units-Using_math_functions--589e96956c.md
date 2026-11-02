---
title: MDN — Using CSS math functions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Using_math_functions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8dce9a19920998fd9d92983b7ce49936ac7701ff7e8e1c946736a04dc19e41f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1103
---

# MDN — Using CSS math functions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`abs()` CSS function](Web-CSS-Reference-Values-abs--3fb1fd84a2.md) · [`atan()` CSS function](Web-CSS-Reference-Values-atan--319c60f122.md) · [`atan2()` CSS function](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Using_math_functions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/using_math_functions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/using_math_functions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**CSS math functions** allow a property value - such as the `height`, `animation-duration`, or `font-size` of an element - to be written as a mathematical expression.

Without using any math, the built-in [CSS units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) like `rem`, `vw`, and `%` are often flexible enough to style HTML elements to achieve a particular user experience.

However, there are cases where we might feel limited by expressing an element's style using a single value and unit. Consider the following examples:

1. We want to set the height of a content area to be "the height of the viewport minus the height of a navbar."
2. We want to add the width of two elements together to define the width of a third element.
3. We want to prevent a variable `font-size` of some text from growing beyond a certain size.

In all of these cases, we need to rely on math to achieve the desired outcomes. One solution could be to rely on mathematical functions defined by JavaScript, and dynamically set element styles based on results calculated by our scripts.

In many instances, including in the examples above, **we can instead utilize math functions built directly into CSS**. This solution is often simpler to implement and faster for the browser to execute than using JavaScript.

In total, developers can use a combination of [nearly two dozen CSS math functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) in their stylesheets. In this guide, we'll exemplify four of the more commonly-used, and introduce those more advanced.

## `calc()`: Basic math operations

In the first two of our three examples above, we want to set the style of an element according to the result of an addition or subtraction operation. This is exactly one of the use cases for [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md).

The **`calc()`** function lets you specify CSS property values using **addition, subtraction, multiplication, and division**. It is often used to combine two CSS values that have different units, such as `%` and `px`.

The `calc()` math function takes a mathematical expression as a parameter and returns the result of that expression, e.g.:

```css
property: calc(expression);
```

### `calc()` Example

Click on the play icon below to see the `calc()` example in the code playground and try it for yourself.

```html hidden
<div class="calc1">
  <code>width: calc(10px + 100px);</code>
</div>
<div class="calc2">
  <code>width: calc(2em * 5);</code>
</div>
<div class="calc3">
  <code>width: calc(100% - 32px);</code>
</div>
<div class="calc4">
  <code>width: calc(var(--predefined-width) - calc(16px * 2));</code>
</div>
```

```css
div {
  background-color: black;
  margin: 4px 0;
  width: 100%;
}

div > code {
  display: block;
  background-color: red;
  color: white;
  height: 48px;
}

.calc1 > code {
  /* Output width: `110px` */
  width: calc(10px + 100px);
}

.calc2 > code {
  /* Output width: `10em` */
  width: calc(2em * 5);
}

.calc3 > code {
  /* Output width: Depends on the container's width */
  width: calc(100% - 32px);
}

.calc4 > code {
  --predefined-width: 100%;
  /* Output width: Depends on the container's width */
  width: calc(var(--predefined-width) - calc(16px * 2));
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Using_math_functions)

## `min()`: Finding the minimum value in a set

There are cases where we don't want the value of a CSS property to exceed a certain number. Say, for example, we want the width of our content container to be the smaller of "the full width of our screen" and "500 pixels." In those cases, we can use the CSS math function [min()](Web-CSS-Reference-Values-min--9752f840bf.md).

The `min()` math function takes a set of comma-separated values as arguments and returns the smallest of those values, e.g.:

```css
width: min(32px, 50%, 2rem);
```

This function is often used to compare two CSS values that have different units, such as `%` and `px`.

### `min()` Example

Click on the play icon below to see the `min()` example in the code playground and try it for yourself.

```html hidden
<div class="min1">
  <code>width: min(9999px, 50%);</code>
</div>
<div class="min2">
  <code>width: min(9999px, 100%);</code>
</div>
<div class="min3">
  <code>width: min(120px, 150px, 90%);</code>
</div>
<div class="min4">
  <code>width: min(80px, 90%);</code>
</div>
```

```css
div {
  background-color: black;
  margin: 4px 0;
  width: 100%;
}

div > code {
  display: block;
  background-color: darkblue;
  color: white;
  height: 48px;
}

.min1 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `50%` of the container's width */
  width: min(9999px, 50%);
}

.min2 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `100%` of the container's width */
  width: min(9999px, 100%);
}

.min3 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `120px` of the container's width */
  width: min(120px, 150px, 90%);
}

.min4 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `80px` of the container's width */
  width: min(80px, 90%);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Using_math_functions)

## `max()`: Finding the maximum value in a set

Similar to `min()`, sometimes we don't want the value of a CSS property to go below a certain number. For example, we might want the width of our content container to be the _larger_ of "the full width of our screen" and "500 pixels." In those cases, we can use the CSS math function [max()](Web-CSS-Reference-Values-max--d4ae5c5429.md).

The `max()` math function takes a set of comma-separated values as arguments and returns the largest of those values, e.g.:

```css
width: max(32px, 50%, 2rem);
```

This function is often used to compare two CSS values that have different units, such as `%` and `px`.

Notice the similarities and differences between the examples for `min()` and `max()`.

### `max()` Example

Click on the play icon below to see the `max()` example in the code playground and try it for yourself.

```html hidden
<div class="max1">
  <code>width: max(50px, 50%);</code>
</div>
<div class="max2">
  <code>width: max(50px, 100%);</code>
</div>
<div class="max3">
  <code>width: max(20px, 50px, 90%);</code>
</div>
<div class="max4">
  <code>width: max(80px, 80%);</code>
</div>
```

```css
div {
  background-color: black;
  margin: 4px 0;
  width: 100%;
  height: 48px;
}

div > code {
  display: block;
  background-color: darkmagenta;
  color: white;
  height: 48px;
}

.max1 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `50%` of the container's width */
  width: max(50px, 50%);
}

.max2 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `100%` of the container's width */
  width: max(50px, 100%);
}

.max3 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `90%` of the container's width */
  width: max(20px, 50px, 90%);
}

.max4 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `80%` of the container's width */
  width: max(80px, 80%);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Using_math_functions)

## `clamp()`: Constraining a value between two values

We can combine the functions of `min()` and `max()` by using [clamp()](Web-CSS-Reference-Values-clamp--d7af24e866.md). The `clamp()` math function takes a minimum value, the value to be clamped, and the maximum value as arguments, e.g.:

```css
/* clamped value: 50%, minimum: 100px, maximum: 300px */
width: clamp(100px, 50%, 300px);
```

- If the value to be clamped is less than the passed minimum value, the function will return the minimum value.
- If the value to be clamped is greater than the passed maximum value, the function will return the maximum value.
- If the value to be clamped is between the passed minimum and maximum values, the function will return the original value to be clamped.

This function is often used to compare two CSS values that have different units, such as `%` and `px`.

### `clamp()` Example

Click on the play icon below to see the `clamp()` example in the code playground and try it for yourself.

```html hidden
<div class="clamp1">
  <code>width: clamp(10%, 1px, 90%);</code>
</div>
<div class="clamp2">
  <code>width: clamp(10%, 9999px, 90%);</code>
</div>
<div class="clamp3">
  <code>width: clamp(125px, 1px, 250px);</code>
</div>
<div class="clamp4">
  <code>width: clamp(25px, 9999px, 150px);</code>
</div>
```

```css
div {
  background-color: black;
  margin: 4px 0;
  width: 100%;
  height: 48px;
}

div > code {
  display: block;
  background-color: darkgreen;
  color: white;
  height: 48px;
}

.clamp1 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `20%` of the container's width */
  width: clamp(20%, 1px, 80%);
}

.clamp2 > code {
  /* Output width: Depends on the container's width; */
  /* on this page, likely to be `90%` of the container's width */
  width: clamp(10%, 9999px, 90%);
}

.clamp3 > code {
  /* Output width: `125px` */
  width: clamp(125px, 1px, 250px);
}

.clamp4 > code {
  /* Output width: `150px` */
  width: clamp(25px, 9999px, 150px);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Using_math_functions)

## Advanced CSS Math Functions

When laying out and styling DOM elements, the four basic math functions [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md), [min()](Web-CSS-Reference-Values-min--9752f840bf.md), [max()](Web-CSS-Reference-Values-max--d4ae5c5429.md), and [clamp()](Web-CSS-Reference-Values-clamp--d7af24e866.md) are often sufficient. However, for advanced uses like mathematics learning materials, 3D visualizations, or CSS animations, you may consider using:

- [Stepped value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
  - [round()](Web-CSS-Reference-Values-round--f2a8f9a672.md): calculates a **value given a rounding strategy**
  - [mod()](Web-CSS-Reference-Values-mod--20c33b51e3.md): calculates the **remainder** of a division operation with the **same sign as the divisor**
  - [rem()](Web-CSS-Reference-Values-rem--e21cb9efe7.md): calculates the **remainder** of a division operation with the **same sign as the dividend**
- [Trigonometric functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
  - [sin()](Web-CSS-Reference-Values-sin--834b32da6a.md): calculates the **trigonometric sine** of a number
  - [cos()](Web-CSS-Reference-Values-cos--c81a2d6e82.md): calculates the **trigonometric cosine** of a number
  - [tan()](Web-CSS-Reference-Values-tan--632120ea6e.md): calculates the **trigonometric tangent** of a number
  - [asin()](https://developer.mozilla.org/en-US/docs/Web/CSS/asin): calculates the **trigonometric inverse** sine of a number
  - [acos()](https://developer.mozilla.org/en-US/docs/Web/CSS/acos): calculates the **trigonometric inverse** cosine of a number
  - [atan()](Web-CSS-Reference-Values-atan--319c60f122.md): calculates the **trigonometric inverse** tangent of a number
  - [atan2()](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md): calculates the **trigonometric inverse** tangent given two numbers
- [Exponential functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
  - [pow()](Web-CSS-Reference-Values-pow--440101e5d8.md): calculates a number **raised to the power** of another number
  - [sqrt()](Web-CSS-Reference-Values-sqrt--3c45dac766.md): calculates the **square root** of a number
  - [hypot()](Web-CSS-Reference-Values-hypot--18a6d81c57.md): calculates the **square root of the sum of the squares** of the given numbers
  - [log()](Web-CSS-Reference-Values-log--cc677d6942.md): calculates the **logarithm** of a number (with `e` as the default base)
  - [exp()](Web-CSS-Reference-Values-exp--8d9ba07c95.md): calculates **`e` raised to the power** of another number
- [Sign functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
  - [abs()](Web-CSS-Reference-Values-abs--3fb1fd84a2.md): calculates the **absolute value** of a number
  - [sign()](Web-CSS-Reference-Values-sign--38521c2422.md): calculates the **sign (positive, negative, or zero)** of a number

## Final thoughts

- You can use CSS math functions to create responsive user interfaces without writing any JavaScript code.
- CSS math functions can sometimes be used instead of [CSS media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) to define layout breakpoints.
- In 2023, members of the Interop Project [selected "CSS Math Functions" as a focus area of improvement](https://github.com/web-platform-tests/interop/blob/main/2023/README.md#css-math-functions). This means that browser vendors are working together to ensure that CSS math functions perform the same across browsers and devices.
