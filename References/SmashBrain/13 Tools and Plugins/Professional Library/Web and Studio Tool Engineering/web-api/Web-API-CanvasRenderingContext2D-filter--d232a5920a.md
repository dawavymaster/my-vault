---
title: 'MDN — CanvasRenderingContext2D: filter property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/filter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e06d2e4a44f79b4780b23d4e437722516ec2cc0a8b1b922c4e5ee97d7dacf9bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 515
---

# MDN — CanvasRenderingContext2D: filter property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [`filter` CSS property](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md) · [`<angle>` CSS type](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md) · [`<filter-function>` CSS type](../web-css/Web-CSS-Reference-Values-filter-function--616cecbe21.md) · [`blur()` CSS function](../web-css/Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md) · [`brightness()` CSS function](../web-css/Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/filter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/filter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/filter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CanvasRenderingContext2D.filter`

## Reference text

The
**`CanvasRenderingContext2D.filter`**
property of the Canvas 2D API provides filter effects such as blurring and grayscaling.
It is similar to the CSS [filter](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md) property and accepts the same values.

## Value

The `filter` property accepts a value of `"none"` or one or more
of the following filter functions in a string.

- [url()](../web-css/Web-CSS-Reference-Values-url_function--0d0626b266.md)
  - : A CSS [url()](../web-css/Web-CSS-Reference-Values-url_function--0d0626b266.md). Takes any URL that resolves to SVG filter element.
    This can be the ID of an element, a path to external XML file, or even a data encoded SVG value.
- [blur()](../web-css/Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
  - : A CSS [&lt;length&gt;](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md). Applies a Gaussian blur to the drawing. It
    defines the value of the standard deviation to the Gaussian function, i.e., how many
    pixels on the screen blend into each other; thus, a larger value will create more
    blur. A value of `0` leaves the input unchanged.
- [brightness()](../web-css/Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
  - : A CSS [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md). Applies a linear multiplier to the drawing,
    making it appear brighter or darker. A value under `100%` darkens the
    image, while a value over `100%` brightens it. A value of `0%`
    will create an image that is completely black, while a value of `100%`
    leaves the input unchanged.
- [contrast()](../web-css/Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
  - : A CSS [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md). Adjusts the contrast of the drawing. A
    value of `0%` will create a drawing that is completely black. A value of
    `100%` leaves the drawing unchanged.
- [drop-shadow()](../web-css/Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
  - : Applies a drop shadow effect to the drawing. A drop shadow is effectively a blurred,
    offset version of the drawing's alpha mask drawn in a particular color, composited
    below the drawing. This function takes up to five arguments:
    - `<offset-x>`
      - : See [&lt;length&gt;](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) for possible
        units. Specifies the horizontal distance of the shadow.
    - `<offset-y>`
      - : See [&lt;length&gt;](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) for possible
        units. Specifies the vertical distance of the shadow.
    - `<blur-radius>`
      - : The larger this value, the bigger the blur, so
        the shadow becomes bigger and lighter. Negative values are not allowed.
    - `<color>`
      - : See [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values for possible
        keywords and notations.

- [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
  - : A CSS [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md). Converts the drawing to grayscale. A value
    of `100%` is completely grayscale. A value of `0%` leaves the
    drawing unchanged.
- [hue-rotate()](../web-css/Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
  - : A CSS [&lt;angle&gt;](../web-css/Web-CSS-Reference-Values-angle--351b81e429.md). Applies a hue rotation on the drawing. A value
    of `0deg` leaves the input unchanged.
- [invert()](../web-css/Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
  - : A CSS [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md). Inverts the drawing. A value of
    `100%` means complete inversion. A value of `0%` leaves the
    drawing unchanged.
- [opacity()](../web-css/Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
  - : A CSS [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md). Applies transparency to the drawing. A
    value of `0%` means completely transparent. A value of `100%`
    leaves the drawing unchanged.
- [saturate()](../web-css/Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
  - : A CSS [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md). Saturates the drawing. A value of
    `0%` means completely un-saturated. A value of `100%` leaves the
    drawing unchanged.
- [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
  - : A CSS [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md). Converts the drawing to sepia. A value of
    `100%` means completely sepia. A value of `0%` leaves the
    drawing unchanged.
- `none`
  - : No filter is applied. Initial value.

## Examples

To view these examples, make sure to use a browser that supports this feature; see the
compatibility table below.

### Applying a blur

This example blurs a piece of text using the `filter` property.

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

ctx.filter = "blur(4px)";
ctx.font = "48px serif";
ctx.fillText("Hello world", 50, 100);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/filter)

### Applying multiple filters

You can combine as many filters as you like. This example applies the
`contrast`, `sepia`, and `drop-shadow` filters to a
photo of a rhino.

#### HTML

```html
<canvas id="canvas" width="400" height="150"></canvas>
<div class="hidden">
  <img
    id="source"
    src="https://mdn.github.io/shared-assets/images/examples/rhino.jpg" />
</div>
```

```css hidden
.hidden {
  display: none;
}
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const image = document.getElementById("source");

image.addEventListener("load", (e) => {
  // Draw unfiltered image
  ctx.drawImage(image, 0, 0, image.width * 0.6, image.height * 0.6);

  // Draw image with filter
  ctx.filter = "contrast(1.4) sepia(1) drop-shadow(-9px 9px 3px #ee8811)";
  ctx.drawImage(image, 400, 0, -image.width * 0.6, image.height * 0.6);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/filter)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/filter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/filter)

## See also

- The interface defining this property: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- CSS [filter](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md)
- CSS [&lt;filter-function&gt;](../web-css/Web-CSS-Reference-Values-filter-function--616cecbe21.md)
