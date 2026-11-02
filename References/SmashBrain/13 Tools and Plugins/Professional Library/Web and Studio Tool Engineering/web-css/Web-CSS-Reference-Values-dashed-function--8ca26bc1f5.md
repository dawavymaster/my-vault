---
title: MDN — `<dashed-function>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7db2125ae09140b333cd22a0fc3124afb0abd1c5167f600ece453fb89b630a56
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 402
upstream_status:
- experimental
---

# MDN — `<dashed-function>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) · [CSS custom functions and mixins](Web-CSS-Guides-Custom_functions_and_mixins--307d4e35ac.md) · [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) · [`@function` CSS at-rule](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) · [Custom properties (--*): CSS variables](Web-CSS-Reference-Properties--bc5a3da729.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/dashed-function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/dashed-function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.dashed-function`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-function)

The **`<dashed-function>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents the syntax used to call [CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md), which are defined using the [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule.

## Syntax

A `<dashed-function>` value consists of the [`--function-name`](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md), followed by parentheses containing the function's arguments (for example, `--my-function(30px, 3)`).

You can include `<dashed-function>` values in place of regular CSS property values or property value components, in cases where you want to dynamically calculate the values based on function logic rather than providing static values.

In cases where you want to [pass comma-containing values as arguments](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md), you can do so by wrapping them in curly braces (`{ }`).

## Examples

For more examples, see our [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) guide.

### Basic `<dashed-function>` usage

This example shows a basic function that returns a semi-transparent version of the color passed to it.

#### HTML

The markup features a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) containing some text content:

```html live-sample___basic-example
<p>Some content</p>
```

#### CSS

In our styles, we first define the CSS custom function. The function is called `--transparent` and accepts two parameters: a color and a numeric alpha channel value. Inside the function body, we use [relative color syntax](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) to transform the passed color into an [`oklch()`](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md) color with an alpha channel equal to the passed alpha value; this becomes the function's `result`:

```css live-sample___basic-example
@function --transparent(--color <color>, --alpha <number>) {
  result: oklch(from var(--color) l c h / var(--alpha));
}
```

Next, we define a `--base-color` custom property with a value of `#faa6ff` on the `:root` element. We assign that property to be the value of the `<p>` element's [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) color, and then set its [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) value to equal a transparent version of the same color. This is done by setting the value to equal the `<dashed-function>` syntax, specifying the `--transparent()` function and passing it arguments of `var(--base-color)` and `0.8`.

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
  background-image: repeating-linear-gradient(
    -45deg,
    transparent 0 20px,
    lightgrey 20px 40px
  );
}
```

```css live-sample___basic-example
:root {
  --base-color: #faa6ff;
}

p {
  width: 50%;
  padding: 30px;
  border-radius: 20px;
  border: 3px solid var(--base-color);
  background-color: --transparent(var(--base-color), 0.8);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-function)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-function)

## See also

- [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md)
- [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule
- [`type()`](Web-CSS-Reference-Values-type--a1da9b3e8b.md) function
- [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md)
- [CSS custom functions and mixins](Web-CSS-Guides-Custom_functions_and_mixins--307d4e35ac.md) module
