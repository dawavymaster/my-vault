---
title: MDN — CSS Painting API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9143a9bf3d1c2e7b3a51cdd016c2cfffa1be346a377f08897de0ec5ac9b22f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 434
upstream_status:
- experimental
---

# MDN — CSS Painting API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Houdini APIs](Web-API-Houdini_APIs--160601f317.md) · [PaintRenderingContext2D](Web-API-PaintRenderingContext2D--1397507a30.md) · [PaintWorkletGlobalScope](Web-API-PaintWorkletGlobalScope--2cab821491.md) · [Worklet](Web-API-Worklet--769d95ef3b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_painting_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_painting_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.PaintWorkletGlobalScope`

## Reference text

[MDN DefaultAPISidebar — CSS Painting API](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API)

The CSS Painting API — part of the [CSS Houdini](Web-API-Houdini_APIs--160601f317.md) umbrella of APIs — allows developers to write JavaScript functions that can draw directly into an element's background, border, or content.

## Concepts and usage

Essentially, the CSS Painting API contains functionality allowing developers to create custom values for [paint()](../web-css/Web-CSS-Reference-Values-image-paint--806f96f3d8.md), a CSS [&lt;image&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/image) function. You can then apply these values to properties like [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) to set complex custom backgrounds on an element.

For example:

```css
aside {
  background-image: paint(my-painted-image);
}
```

The API defines a [worklet](Web-API-Worklet--769d95ef3b.md) that can be used to programmatically generate an image that responds to computed style changes. To find out more about how this is used, consult [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md).

## Interfaces

- [PaintWorkletGlobalScope](Web-API-PaintWorkletGlobalScope--2cab821491.md)
  - : The global execution context of the paint worklet.
- [PaintRenderingContext2D](Web-API-PaintRenderingContext2D--1397507a30.md)
  - : The rendering context for the CSS Painting API's rendering context for drawing to the bitmap.
- [PaintSize](https://developer.mozilla.org/en-US/docs/Web/API/PaintSize)
  - : Represents the size of the output bitmap that the author should draw.

## Examples

The following example creates a list of items with a background image that rotates between three different colors and three widths.
In [a supporting browser](#browser_compatibility) you will see something like the image below.

[Source image: The width and color of the background image changes based on the custom properties](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API/Guide/boxbg.png)

To achieve this we'll define two custom CSS properties, `--box-color` and `--width-subtractor`.

### The paint worklet

The worklet is an external JavaScript file (in this case we've called it `boxbg.js`) which defines a paint [worklet](Web-API-Worklet--769d95ef3b.md).
Using the worklet, we can access CSS properties (and custom properties) of elements:

```js
registerPaint(
  "boxbg",
  class {
    static get contextOptions() {
      return { alpha: true };
    }
    /*
      Retrieve any custom properties (or regular properties,
      such as 'height') defined for the element, and return
      them as an array.
    */
    static get inputProperties() {
      return ["--box-color", "--width-subtractor"];
    }

    paint(ctx, size, props) {
      /*
        ctx -> drawing context
        size -> paintSize: width and height
        props -> properties: get() method
      */
      ctx.fillStyle = props.get("--box-color");
      ctx.fillRect(
        0,
        size.height / 3,
        size.width * 0.4 - props.get("--width-subtractor"),
        size.height * 0.6,
      );
    }
  },
);
```

We used the `inputProperties()` method in the `registerPaint()` class to get the values of two custom properties set on an element that has `boxbg` applied to it and then used those within our `paint()` function. The `inputProperties()` method can return all properties affecting the element, not just custom properties.

### Using the paint worklet

#### HTML

```html live-sample___example-boxbg
<ul>
  <li>item 1</li>
  <li>item 2</li>
  <li>item 3</li>
  <li>item 4</li>
  <li>item 5</li>
  <li>item 6</li>
  <li>item 7</li>
  <li>item 8</li>
  <li>item 9</li>
  <li>item 10</li>
  <li>item N</li>
</ul>
```

#### CSS

In our CSS, we define the `--box-color` and `--width-subtractor` custom properties.

```css live-sample___example-boxbg
body {
  font: 1.2em / 1.2 sans-serif;
}
li {
  background-image: paint(boxbg);
  --box-color: hsl(55 90% 60%);
}

li:nth-of-type(3n) {
  --box-color: hsl(155 90% 60%);
  --width-subtractor: 20;
}

li:nth-of-type(3n + 1) {
  --box-color: hsl(255 90% 60%);
  --width-subtractor: 40;
}
```

#### JavaScript

The setup and logic of the paint worklet is in the external script.
To register the worklet, we need to call [addModule()](Web-API-Worklet-addModule--9b2a77f100.md) from our main script:

```js live-sample___example-boxbg
CSS.paintWorklet.addModule(
  "https://mdn.github.io/houdini-examples/cssPaint/intro/worklets/boxbg.js",
);
```

In this example, the worklet is hosted at `https://mdn.github.io/`, but your worklet may be a relative resource like so:

```js
CSS.paintWorklet.addModule("boxbg.js");
```

#### Result

While you can't play with the worklet's script, you can alter the custom property values in DevTools to change the colors and width of the background image.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Painting_API)

## See also

- [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [Houdini APIs](Web-API-Houdini_APIs--160601f317.md)
