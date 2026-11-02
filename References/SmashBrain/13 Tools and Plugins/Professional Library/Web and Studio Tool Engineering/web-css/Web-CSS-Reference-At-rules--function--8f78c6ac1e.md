---
title: MDN — `@function` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9caf8d4b937bc7611e402fe061579f9360653804e22ce0a1401fb9f294ed024b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1520
upstream_status:
- experimental
---

# MDN — `@function` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) · [CSS custom functions and mixins](Web-CSS-Guides-Custom_functions_and_mixins--307d4e35ac.md) · [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@layer` CSS at-rule](Web-CSS-Reference-At-rules--layer--f3dc42e736.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.function`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function)

The **`@function`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) enables defining [CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md). Once defined, a custom function can be called using the [&lt;dashed-function&gt;](Web-CSS-Reference-Values-dashed-function--8ca26bc1f5.md) syntax (for example, `--my-function(30px, 3)`) within any property value.

## Syntax

```css
@function --function-name(<function-parameter>#?) [returns <css-type>]? {
  <declaration-rule-list>
}

<function-parameter> = --param-name <css-type>? [ : <default-value> ]?
```

The different parts of the `@function` syntax are as follows:

- `--function-name`
  - : The identifying name of the function, a [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) that starts with `--` and is followed by a valid, user-defined identifier. It is case-sensitive.
- `<function-parameter>#?` *[optional]*
  - : Zero or more function parameter definitions. Multiple parameter definitions are separated by commas. Each parameter consists of:
    - `--param-name`
      - : A [CSS custom property](Web-CSS-Reference-Properties--bc5a3da729.md) name to identify the parameter, a [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) that starts with `--` and is followed by a valid, user-defined identifier. It is case-sensitive. Function parameters can be considered custom properties that are locally scoped to the function body.
    - `<css-type>` *[optional]*
      - : A CSS data type or a [type()](Web-CSS-Reference-Values-type--a1da9b3e8b.md) function that defines the accepted data type(s) for the parameter. If this is not specified, any data type will be valid for the parameter (the same as specifying `type(*)`).
    - `<default-value>` *[optional]*
      - : A CSS value specifying the default value to assign to the parameter if it is not specified when the function is called. This value must be valid according to the `<css-type>` if specified. The default value is separated from the other parts of the parameter definition with a colon (`:`).
- `[returns <css-type>]?` *[optional]*
  - : A CSS data type or a [type()](Web-CSS-Reference-Values-type--a1da9b3e8b.md) function, preceded by the keyword `returns`, which defines the accepted return type(s) for the parameter. If this is not specified, any data type will be valid for the parameter (the same as specifying `returns type(*)`), although bear in mind that the function will be invalid if the return type does not match the type produced by the `result` descriptor.
- `<declaration-rule-list>`
  - : One or more CSS declarations or at-rules that define the body of the function, which contains its logic. Included declarations can include:
    - CSS custom properties, which are locally scoped to the function body.
    - The `result` descriptor, either directly inside the `@function` at-rule, or inside a nested at-rule.

### Descriptors

- `result`
  - : A valid property value that defines the result returned by the CSS custom function. The expression contained in the value is evaluated, and the result is returned.

## Description

CSS custom functions allow you to define reusable sections of logic that will return different values depending on the parameters they accept as inputs and the logic defined inside the function body.

A typical CSS function looks like this:

```css
@function --transparent(--color, --alpha) {
  result: oklch(from var(--color) l c h / var(--alpha));
}
```

The function has a name of `--transparent` and takes two custom properties as parameters, `--color` and `--alpha`, which can be used locally inside the function body. The body contains a single line, which is a `result` descriptor that defines the value returned by the function. The value of the `result` descriptor uses [CSS relative color syntax](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) to convert the input `--color` value into an [color_value/oklch](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md) color with the alpha channel value specified in the input `--alpha` value.

You can then call this function anywhere you want to produce a semi-transparent version of an existing color, for example:

```css
section {
  --base-color: #faa6ff;
  background-color: --transparent(var(--base-color), 0.8);
}
```

The function is called by using [&lt;dashed-function&gt;](Web-CSS-Reference-Values-dashed-function--8ca26bc1f5.md) syntax, which is the function name with parentheses on the end. The desired argument values are specified inside the parentheses.

> [!NOTE]
> If multiple CSS functions are given the same name, the function in the stronger cascade [@layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md) wins. If all of them are in the same layer, the function defined last in the source order wins.

### Specifying data types

It is possible to specify data types for the function parameters and return types. For example:

```css
@function --transparent(--color <color>, --alpha <number>) returns <color> {
  result: oklch(from var(--color) l c h / var(--alpha));
}
```

Now the function will only produce a valid value if the input arguments are a [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), respectively, and the `result` is a [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color). If not, for example:

```css
section {
  --base-color: #faa6ff;
  background-color: --transparent(var(--base-color), 50%);
}
```

then the value will become invalid at computed-value time (because the specified `--alpha` argument is a `<percentage>` and not a `<number>` as expected) and the `background-color` will end up being set to `transparent`.

You can specify multiple accepted data types using a [type()](Web-CSS-Reference-Values-type--a1da9b3e8b.md) function with the `|` symbol as a separator, for example:

```css
@function --transparent(--color <color>, --alpha type(<number> | <percentage>))
  returns <color> {
  result: oklch(from var(--color) l c h / var(--alpha));
}
```

With this adjustment, the `--transparent(var(--base-color), 50%)` function call is now valid.

### Specifying default values

You can also specify default values for parameters, after a colon at the end of their definition. For example:

```css
@function --transparent(--color <color>, --alpha <number>: 0.8) returns <color> {
  result: oklch(from var(--color) l c h / var(--alpha));
}
```

The `--alpha` parameter's default value is now `0.8`. If you want to use this value, you can omit the second argument when calling the function:

```css
section {
  --base-color: #faa6ff;
  background-color: --transparent(var(--base-color));
}
```

> [!NOTE]
> If an invalid value is passed in as a function argument and a default value is specified in that parameter definition, the invalid value will be ignored, and the default value will be used instead.

### Passing comma-containing values as arguments

In the next example, the `--max-plus-x()` function expects to be passed a comma-separated list of lengths and a single length as arguments. It uses the CSS [max()](Web-CSS-Reference-Values-max--d4ae5c5429.md) function to determine which of the list of lengths is the largest, adds it to the single length, then returns the result.

```css
@function --max-plus-x(--list <length>#, --x <length>) {
  result: calc(max(var(--list)) + var(--x));
}
```

The first argument needs to be a comma-separated list, which could be misinterpreted as three separate arguments. To get around this problem, you can wrap the value in curly braces when passing it into the function call:

```css
div {
  width: --max-plus-x({1px, 7px, 2px}, 3px); /* 10px */
}
```

### Including custom properties inside functions

As we've already seen, function parameters are defined as custom properties, which are then available inside the function body.

You can also specify custom properties inside the function body that will act as locally-scoped constants. In the following example, we define a function called `--anim-1s()`, which returns an [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand value where the duration and easing values are always the same, and only the animation name and count are varied.

```css
@function --anim-1s(--animation, --count) {
  --duration: 1s;
  --easing: linear;
  result: var(--animation) var(--duration) var(--count) var(--easing);
}
```

This kind of usage allows you to write easier, more expressive syntax for animations, provided you know that you always want the duration and easing function to be the same:

```css
animation: --anim-1s(bounce, 2);
```

It is also worth noting that you can call one custom function from inside another. In such cases, a custom function can access local variables and function parameters from functions higher up in the call stack. Here, the outer function's parameter and local custom property will be available inside the scope of the inner function:

```css
@function --outer(--outer-arg) {
  --outer-local: 2;
  result: --inner();
}

@function --inner() returns <number> {
  result: calc(var(--outer-arg) + var(--outer-local));
}

div {
  z-index: --outer(1); /* 3 */
}
```

In addition, custom properties defined on the same element where the custom function is being called will be available to it:

```css
@function --double-z() returns <number> {
  result: calc(var(--z) * 2);
}

div {
  --z: 3;
  z-index: --double-z(); /* 6 */
}
```

When a custom property of the same name is defined in multiple places, function parameters override custom properties defined on the same element, and local custom properties defined inside the function body override both. In the following example, the `--add-a-b-c()` function uses the `--a` property from the `div` rule's custom property, the `--b` property from the function parameter, and the `--c` local custom property.

```css
@function --add-a-b-c(--b, --c) {
  --c: 300;
  result: calc(var(--a) + var(--b) + var(--c));
}

div {
  --a: 1;
  --b: 2;
  --c: 3;
  z-index: --add-a-b-c(20, 30); /* 321 */
}
```

### Including complex logic

You can include more complex logic in functions using constructs such as [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rules and [if()](Web-CSS-Reference-Values-if--e4f2759e8b.md) functions. For example, the next function takes two arguments, one for a narrow-screen layout and one for a wide-screen layout. It returns the latter by default, but returns the former when the viewport width is less than `700px` wide, as detected using a media query.

```css
@function --narrow-wide(--narrow, --wide) {
  result: var(--wide);
  @media (width < 700px) {
    result: var(--narrow);
  }
}
```

You can include multiple `result` descriptors to express different results for different logic outcomes.

> [!NOTE]
> CSS functions behave in the same way as the rest of CSS regarding conflict resolution — last in source order wins. Therefore, in the above function, the `result` is `var(--wide)` unless the media query test returns true, in which case it is overridden by `var(--narrow)`.
>
> There are no early returns in CSS functions like there are in JavaScript functions. In the above function, if the media query was written first, before the single `result` line, the `result` would always be `var(--wide)` because it would override `var(--narrow)` in cases where the media query test returns true.

We could rewrite the CSS custom function to use an `if()` function instead:

```css
@function --narrow-wide(--narrow, --wide) {
  result: if(media(width < 700px): var(--narrow) ; else: var(--wide));
}
```

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function)

## Examples

For more examples, see our [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) guide.

### Basic `@function` usage

This example shows a basic function that doubles the value passed into it.

#### HTML

The markup features a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element containing some text content:

```html live-sample___basic-example
<p>Some content</p>
```

#### CSS

In our styles, we first define the CSS custom function. The function is called `--double`, and accepts a single parameter of any type, which we've called `--value`. Inside the function body, we include a `result` descriptor that uses the [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) function to double the passed argument:

```css live-sample___basic-example
@function --double(--value) {
  result: calc(var(--value) * 2);
}
```

Next, we define a `--base-spacing` custom property with a value of `10px`. We assign that property to the [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) value, but then double it for the [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) value using the `--double()` custom function.

```css hidden live-sample___basic-example
html,
body {
  height: 100%;
}

body {
  margin: 0;
  display: grid;
  place-items: center;
  font-family: system-ui;
}
```

```css live-sample___basic-example
p {
  --base-spacing: 10px;
  border-radius: var(--base-spacing);
  padding: --double(var(--base-spacing));
  width: 50%;
  background-color: wheat;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@function)

## See also

- [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md)
- [&lt;dashed-function&gt;](Web-CSS-Reference-Values-dashed-function--8ca26bc1f5.md) data type
- [`type()`](Web-CSS-Reference-Values-type--a1da9b3e8b.md) function
- [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md)
- [CSS custom functions and mixins](Web-CSS-Guides-Custom_functions_and_mixins--307d4e35ac.md) module
