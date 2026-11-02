---
title: MDN — `type()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a700389efa45eaaea19722a9c289b03b98c9bc588cb657437627b176a2eb3d97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 853
upstream_status:
- experimental
---

# MDN — `type()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) · [`@function` CSS at-rule](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) · [`@property` CSS at-rule](Web-CSS-Reference-At-rules--property--403931287f.md) · [`syntax` CSS at-rule descriptor](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) · [Custom properties (--*): CSS variables](Web-CSS-Reference-Properties--bc5a3da729.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.type`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/type)

The **`type()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) allows you to specify a particular data type, and is used by the following CSS features:

- The [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md) function, to specify the data type that an attribute value should be parsed into.
- The [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule, to specify the permitted data types for [CSS custom function](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) parameters and results.

> [!NOTE]
> The [@property](Web-CSS-Reference-At-rules--property--403931287f.md) at-rule [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) descriptor value uses the same `<syntax>` to define the permitted data types for registered [custom properties](Web-CSS-Reference-Properties--bc5a3da729.md), however, this always takes the form of a string.

## Syntax

```css
/* Single value */
type(<color>)
type(auto)

/* "|" combinator for multiple types */
type(<length> | <percentage>)

/* Space-separated list of values */
type(<color>+)

/* Comma-separated list of values */
type(<length>#)

/* Multiple keywords */
type(red | blue | green)

/* Combination of data type and keyword */
type(<percentage> | auto)

/* Universal syntax value */
type(*)
```

### Parameters

The `type()` function's syntax is as follows:

```plain
type(<syntax>)
```

The `<syntax>` parameter is an expression defining the data type. This can take the following forms:

- `<ident>`
  - : A CSS keyword value, written without angle brackets.

- `<syntax-type>`
  - : A type name, written in angle brackets, representing a CSS data type. The following data types are supported:
    - `<angle>`
      - : Accepts any valid [angle](Web-CSS-Reference-Values-angle--351b81e429.md) value.
    - `<color>`
      - : Accepts any valid [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value.
    - `<custom-ident>`
      - : Accepts any valid [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) value.
    - `<image>`
      - : Accepts any valid [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value.
    - `<integer>`
      - : Accepts any valid [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) value.
    - `<length>`
      - : Accepts any valid [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value.
    - `<length-percentage>`
      - : Accepts any valid [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value and any valid [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) expression combining `<length>` and `<percentage>` values.
    - `<number>`
      - : Accepts any valid [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) value.
    - `<percentage>`
      - : Accepts any valid [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value.
    - `<resolution>`
      - : Accepts any valid [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md) value.
    - `<string>`
      - : Accepts any valid [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) value.
    - `<time>`
      - : Accepts any valid [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md) value.
    - `<transform-function>`
      - : Accepts any valid [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md) value.
    - `<transform-list>`
      - : Accepts a list of valid [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md) values. It is equivalent to `"<transform-function>+"`, and may not be followed by a `+` or `#` token.
    - `<url>`
      - : Accepts any valid [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) value.

- `*`
  - : The universal syntax.

You can combine `<syntax-type>` values using the following tokens:

- `+`
  - : A space-separated list of values is expected.
- `#`
  - : A comma-separated list of values is expected.

In addition, the `|` token can be used as a separator when specifying multiple values or combining `<ident>` and `<syntax-type>` values for the expected syntax.

### Return value

A data type definition.

## Description

The `type()` function is used when you need to define a data type. It can be considered as a subset of the overall value definition syntax used to define the set of valid values for every CSS property and function.

Most commonly, you'll see `type()` used to specify a single data type. The next example uses the [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md) function to set the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) property equal to the value of a user-defined `data-background` function. The required data type for the value has been specified as a [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color).

```css
background-color: attr(data-background type(<color>), red);
```

You could also specify an exact keyword requirement (for example, `type(blue)`), but this would be overly limiting.

Specifying `type(*)` permits any valid CSS value. This is the universal syntax, which cannot be multiplied or combined with other syntax components.

### Specifying multiple permitted types

You can use the `|` token as a separator when specifying a range of permitted data types, keywords, or a combination of both. For example:

- `type(<length> | <percentage>)`
- `type(red | green)`
- `type(<length> | auto)`

The following example shows how a [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule can be used to define a [custom function](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) that takes two color parameters, and returns the first one unless the viewport width is less than `700px`, in which case it returns the second one. The first one is allowed to be `red` or `green`, while the second one has to be `blue`.

```css
@function --color-choice(--color1 type(red | green), --color2 blue) {
  result: var(--color1);
  @media (width < 700px) {
    result: var(--color2);
  }
}
```

> [!NOTE]
> In the case of `@function` data types, you can omit the `type()` function and just include the value in cases where only one data type or keyword is specified. This is the case with the `blue` type definition in the previous custom function. This doesn't work with the `attr()` function.

### Specifying lists of types

The `+` and `#` tokens can be appended to a `<syntax-type>` to specify that you are expecting a space-separated list or a comma-separated list, respectively. For example:

- A `<color>+` parameter expects a space-separated list of `<color>` values, for example `red blue #a60000 rgb(234 45 100)`.
- A `<length>#` parameter expects a comma-separated lists of `<length>` values, for example `30px, 1em, 15vw`.

You can combine multiple tokens using `|` as a separator. For example, `<color># | <integer>#` would expect a comma-separated list of `<color>` values or a comma-separated list of `<integer>` values.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/type)

## Examples

You can find several other examples in the [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md) and [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) documentation.

### Basic `@function` data type definition

This example defines a CSS custom function that combines multiple strings.

#### HTML

The HTML contains a single [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element with some text content.

```html live-sample___basic-data-type
<section>What you gonna say?</section>
```

#### CSS

In the CSS, we start by specifying a `@function` called `--combine-strings`. This has a parameter called `--strings`, the data type of which is specified as one or more space-separated `<string>` values. It returns the string values with a space and a heart emoji appended onto the end.

```css-nolint live-sample___basic-data-type
@function --combine-strings(--strings type(<string>+)) {
  result: var(--strings) " ❤️";
}
```

We then specify some basic styles for the `<section>` element and use the `--combine-strings()` function to specify the value of its [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property, including two space-separated strings as the argument.

```css live-sample___basic-data-type
section {
  font-family: system-ui;
  background-color: lime;
  padding: 20px;
}

section::after {
  content: --combine-strings("hello" "goodbye");
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/type)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/type)

## See also

- [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rule
- [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md) function
- [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md)
