---
title: MDN — `drop-shadow()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/drop-shadow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c0c54f5df7957f0f30f9f2ac3a02b70bf11c8ddef342dafdd4f3c17430f9634
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
---

# MDN — `drop-shadow()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [Introduction to text shadows](Web-CSS-Guides-Text_decoration-Text_shadows--1d981c6aed.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/drop-shadow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/drop-shadow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/filter-function/drop-shadow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.filter-function.drop-shadow`

## Reference text

The **`drop-shadow()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) applies a drop shadow effect to the input image. Its result is a [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md).

[MDN InteractiveExample — CSS Demo: drop-shadow()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/drop-shadow)

```css interactive-example-choice
filter: drop-shadow(30px 10px 4px #4444dd);
```

```css interactive-example-choice
filter: drop-shadow(0 -6mm 4mm rgb(160 0 210));
```

```css interactive-example-choice
filter: drop-shadow(0 0 0.75rem crimson);
```

```html interactive-example
<section id="default-example">
  <img
    class="transition-all"
    id="example-element"
    src="/shared-assets/images/examples/firefox-logo.svg"
    width="200" />
</section>
```

A drop shadow is effectively a blurred, offset version of the input image's alpha mask, drawn in a specific color and composited below the image.

> [!NOTE]
> This function is somewhat similar to the [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) property. The `box-shadow` property creates a rectangular shadow behind an element's _entire box_, while the `drop-shadow()` filter function creates a shadow that conforms to the shape (alpha channel) of the _image itself_.

## Syntax

```css
/* Two length values */
/* drop-shadow( <length> <length> ) */
drop-shadow(5px 5px)

/* Three length values */
/* drop-shadow( <length> <length> <length> ) */
drop-shadow(5px 5px 15px)

/* Two length values and a color */
/* drop-shadow( <length> <length> <color> ) */
drop-shadow(5px 5px red)

/* Three length values and a color */
/* drop-shadow( <length> <length> <length> <color> ) */
drop-shadow(5px 5px 15px red)

/* The order of color and length values can be changed */
/* drop-shadow( <color> <length> <length> <length> ) */
drop-shadow(#ee2233 0.5rem 0.5rem 1rem)

/* Pass multiple drop-shadows to a filter to stack them */
drop-shadow(10px 10px red) drop-shadow(-5px -5px yellow)
```

The `drop-shadow()` function accepts a parameter of type `<shadow>` (defined in the [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) property), with the exception that the `inset` keyword and `spread` parameters are not allowed.

### Parameters

- `<color>` *[optional]*
  - : Specifies the color for the shadow. If not specified, the value of the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property defined in the parent element is used.

- `<length>`
  - : Specifies the offset length of the shadow. This parameter accepts two or three values. If two values are specified, they are interpreted as `<offset-x>` (horizontal offset) and `<offset-y>` (vertical offset) values. Negative `<offset-x>` value places the shadow to the left of the element. Negative `<offset-y>` value places the shadow above the element. If a third value is specified, it is interpreted as `<standard-deviation>`, which is the value of the standard deviation to the [Gaussian blur](https://en.wikipedia.org/wiki/Gaussian_blur) function. A larger `<standard-deviation>` value creates a larger and more blurred shadow. Negative values for `<standard-deviation>` are not allowed.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/drop-shadow)

## Examples

### Setting a drop shadow

```html
<div>drop-shadow(16px 16px)</div>
<div>drop-shadow(16px 16px red)</div>
<div>drop-shadow(red 1rem 1rem 10px)</div>
<div>drop-shadow(-16px -16px red)</div>
<div>
  drop-shadow(1px 1px red) drop-shadow(1px -1px red) drop-shadow(-1px 1px red)
  drop-shadow(-1px -1px red)
</div>
```

```css
div {
  display: inline-block;
  margin: 0 0.5rem 2rem 1rem;
  padding: 0.5rem;
  height: 100px;
  width: 190px;
  vertical-align: top;
  background-color: #222222;

  color: lime;
}

div:nth-child(1) {
  filter: drop-shadow(16px 16px);
}

div:nth-child(2) {
  filter: drop-shadow(16px 16px red);
}

div:nth-child(3) {
  filter: drop-shadow(red 1rem 1rem 10px);
}

div:nth-child(4) {
  filter: drop-shadow(-16px -16px red);
}

div:nth-child(5) {
  filter: drop-shadow(1px 1px red) drop-shadow(1px -1px red)
    drop-shadow(-1px 1px red) drop-shadow(-1px -1px red);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/drop-shadow)

In the absence of a `<color>` value in the `drop-shadow()` function in the first box, the shadow uses the value of the `color` property from the element (`lime`). The second and third shadows illustrate that the length and color values can be specified in any order. The third shadow shows the blurring effect when a third `<length>` value is specified. The fourth shadow uses negative offsets, which shift the shadow to the left and top. The fifth example shows how to use multiple drop-shadows on a single element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/drop-shadow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/drop-shadow)

## See also

- [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) functions:
  - [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
  - [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
  - [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
  - [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
  - [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
  - [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
  - [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
  - [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
  - [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
- [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md)
- [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md)
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
- [Introduction to text shadows](Web-CSS-Guides-Text_decoration-Text_shadows--1d981c6aed.md)
- [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) module
