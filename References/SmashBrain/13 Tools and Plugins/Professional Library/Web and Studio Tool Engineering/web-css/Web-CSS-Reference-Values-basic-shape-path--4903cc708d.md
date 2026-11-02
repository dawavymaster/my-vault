---
title: MDN — `path()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07c50a1feb317f8acfcda7d4a956b6e0256140afb31c6e3dee2b76fb80e957e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 514
---

# MDN — `path()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS motion path](Web-CSS-Guides-Motion_path--0a7aba4c1d.md) · [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) · [Overview of shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md) · [Numeric data types](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) · [`border-shape` CSS property](Web-CSS-Reference-Properties-border-shape--3d7523f978.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/path/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/basic-shape/path/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.basic-shape.path`

## Reference text

The **`path()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) accepts an [SVG path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) string, and is used in the [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) and [CSS motion path](Web-CSS-Guides-Motion_path--0a7aba4c1d.md) modules to enable a shape to be drawn. The `path()` function is a [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type value. It can be used in the CSS [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) and [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) properties and in the SVG [`d`](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) attribute.

There are some limitations to using the `path()` function. The path has to be defined as a single string, so a custom path can't be created using variables ([`var()`](Web-CSS-Reference-Values-var--5d74ca948d.md) functions). Also, all the lengths in the path are implicitly defined in [pixel](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`px`) units; other units can't be used. The [`shape()`](Web-CSS-Reference-Values-basic-shape-shape--b26ee20217.md) function offers more flexibility than the `path()` function.

[MDN InteractiveExample — CSS Demo: path()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path)

```css interactive-example-choice
clip-path: path(
  "M  20  240 \
 L  20  80 L 160  80 \
 L 160  20 L 280 100 \
 L 160 180 L 160 120 \
 L  60 120 L  60 240 Z"
);
```

```css interactive-example-choice
clip-path: path(
  "M 20 240 \
 C 20 0 300 0 300 240 Z"
);
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element"></div>
</section>
```

```css interactive-example
#default-example {
  background: #ffee99;
}

#example-element {
  background: linear-gradient(to bottom right, #ff5522, #0055ff);
  width: 100%;
  height: 100%;
}
```

## Syntax

```css
path("M 10 80 C 40 10, 65 10, 95 80 S 150 150, 180 80")

/* When used in clip-path only */
path(evenodd,"M 10 80 C 40 10, 65 10, 95 80 S 150 150, 180 80")
```

### Parameters

- [`<fill-rule>`](../web-svg/Web-SVG-Reference-Attribute-fill-rule--b7df4df0b9.md) *[optional]*
  - : Defines what parts of the path are inside the shape. The possible values include:
    - `nonzero`: A point is considered inside the shape if a ray drawn from the point crosses more left-to-right than right-to-left path segments, resulting in a non-zero count. This is the default value when `<fill-rule>` is omitted.

    - `evenodd`: A point is considered to be inside the shape if a ray drawn from the point crosses an odd number of path segments. This means that for each time the ray enters the shape, it has not exited an equal number of times, indicating an odd count of entries without corresponding exits.

    > [!WARNING]
    > `<fill-rule>` is not supported in [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) and using it invalidates the property.

- [string](Web-CSS-Reference-Values-string--e0166458c2.md)
  - : A [data string](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md), contained in quotes, which defines an [SVG path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path). The SVG path data string contains [path commands](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md) that implicitly use pixel units. An empty path is considered invalid.

### Return value

Returns a [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) value.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path)

## Examples

### Using a `path()` function as an `offset-path` value

A `path()` function has been provided as an [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) value in the following example to create an elliptical path for a ball to move along.

```html
<div id="path">
  <div id="ball"></div>
</div>
<button>animate</button>
```

```css
#path {
  margin: 40px;
  width: 400px;
  height: 200px;

  /* draw the gray ramp */
  background: radial-gradient(at 50% 0%, transparent 70%, grey 70%, grey 100%);
}

#ball {
  width: 30px;
  height: 30px;
  background-color: red;
  border-radius: 50%;

  /* mark the elliptical path */
  offset-path: path("M 15 15 A 6 5.5 10 0 0 385 15");
}
```

```js
const btn = document.querySelector("button");
const ball = document.getElementById("ball");

btn.addEventListener("click", () => {
  btn.setAttribute("disabled", true);
  setTimeout(() => btn.removeAttribute("disabled"), 6000);

  ball.animate(
    // animate the offset path
    { offsetDistance: [0, "100%"] },
    {
      duration: 1500,
      iterations: 4,
      easing: "cubic-bezier(.667,0.01,.333,.99)",
      direction: "alternate",
    },
  );
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path)

### Modify the value of the SVG path d attribute

The `path()` can be used to modify the value of the SVG [`d` attribute](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md), which can also be set to `none` in your CSS.

The "V" symbol will flip vertically when you hover over it, if `d` is supported as a CSS property.

#### CSS

```css
html,
body,
svg {
  height: 100%;
}

/* This path is displayed on hover */
#svg_css_ex1:hover path {
  d: path("M20,80 L50,20 L80,80");
}
```

#### HTML

```html
<svg id="svg_css_ex1" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <path fill="none" stroke="red" d="M20,20 L50,80 L80,20" />
</svg>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/basic-shape/path)

## See also

- [border-shape](Web-CSS-Reference-Properties-border-shape--3d7523f978.md), [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md)
- [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) module
- [Overview of CSS shapes](Web-CSS-Guides-Shapes-Overview--34f3f7a42b.md)
- [The SVG `path` syntax: an illustrated guide](https://css-tricks.com/svg-path-syntax-illustrated-guide/) via CSS-tricks (2021)
