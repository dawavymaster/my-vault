---
title: MDN — Basic usage of canvas
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Basic_usage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c77952ec5f3c1bd06cb8fd7c257e14f6fc141a8a4c8900e58aa86d0669ece723
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 913
---

# MDN — Basic usage of canvas

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [Applying styles and colors](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Basic_usage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/basic_usage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/basic_usage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Basic_usage) [MDN PreviousNext — Web/API/Canvas_API/Tutorial](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Basic_usage)

Let's start this tutorial by looking at the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) [HTML](../glossary/Glossary-HTML--e5274ed210.md) element itself. At the end of this page, you will know how to set up a canvas 2D context and have drawn a first example in your browser.

## The `<canvas>` element

```html
<canvas id="canvas" width="150" height="150"></canvas>
```

At first sight a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) looks like the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, with the only clear difference being that it doesn't have the `src` and `alt` attributes. Indeed, the `<canvas>` element has only two attributes, [`width`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) and [`height`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md). These are both optional and can also be set using [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) [properties](Web-API-HTMLCanvasElement--11b3b2db7c.md). When no `width` and `height` attributes are specified, the canvas will initially be **300 pixels** wide and **150 pixels** high. The element can be sized arbitrarily by [CSS](../glossary/Glossary-CSS--1deefa136a.md), but during rendering the image is scaled to fit its layout size: if the CSS sizing doesn't respect the ratio of the initial canvas, it will appear distorted.

> [!NOTE]
> If your renderings seem distorted, try specifying your `width` and `height` attributes explicitly in the `<canvas>` attributes, and not using CSS.

The [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute isn't specific to the `<canvas>` element but is one of the [global HTML attributes](../web-html/Web-HTML-Reference-Global_attributes--780384c16d.md) which can be applied to any HTML element (like [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) for instance). It is always a good idea to supply an `id` because this makes it much easier to identify it in a script.

The `<canvas>` element can be styled just like any normal image ([margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md), [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md)…). These rules, however, don't affect the actual drawing on the canvas. We'll see how this is done in a [dedicated chapter](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md) of this tutorial. When no styling rules are applied to the canvas it will initially be fully transparent.

### Accessible content

The `<canvas>` element, like the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md), and [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) elements, must be made accessible by providing fallback text to be displayed when the media doesn't load or the user is unable to experience it as intended. You should always provide fallback content, captions, and alternative text, as appropriate for the media type.

Providing fallback content is very straightforward: just insert the alternate content inside the `<canvas>` element to be accessed by screen readers, spiders, and other automated bots. Browsers, by default, will ignore the content inside the container, rendering the canvas normally unless `<canvas>` isn't supported.

For example, we could provide a text description of the canvas content or provide a static image of the dynamically rendered content. This can look something like this:

```html
<canvas id="stockGraph" width="150" height="150">
  current stock price: $3.15 + 0.15
</canvas>

<canvas id="clock" width="150" height="150">
  <img src="images/clock.png" width="150" height="150" alt="A clock" />
</canvas>
```

Telling the user to use a different browser that supports canvas does not help users who can't read the canvas at all. Providing useful fallback text or sub DOM adds accessibility to an otherwise non-accessible element.

### Required `</canvas>` tag

As a consequence of the way fallback is provided, unlike the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element **requires** the closing tag (`</canvas>`). If this tag is not present, the rest of the document would be considered the fallback content and wouldn't be displayed.

If fallback content is not needed, a simple `<canvas id="foo" role="presentation" …></canvas>` is fully compatible with all browsers that support canvas at all. This should only be used if the canvas is purely presentational.

## The rendering context

The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element creates a fixed-size drawing surface that exposes one or more **rendering contexts**, which are used to create and manipulate the content shown. In this tutorial, we focus on the 2D rendering context. Other contexts may provide different types of rendering; for example, [WebGL](Web-API-WebGL_API--9deccaa3de.md) uses a 3D context based on [OpenGL ES](https://www.khronos.org/opengles/).

The canvas is initially blank. To display something, a script first needs to access the rendering context and draw on it. The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element has a method called [getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md), used to obtain the rendering context and its drawing functions. `getContext()` takes one parameter, the type of context. For 2D graphics, such as those covered by this tutorial, you specify `"2d"` to get a [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md).

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
```

The first line in the script retrieves the node in the DOM representing the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element by calling the [document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md) method. Once you have the element node, you can access the drawing context using its `getContext()` method.

## Checking for support

The fallback content is displayed in browsers which do not support [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md). Scripts can also check for support programmatically by testing for the presence of the `getContext()` method. Our code snippet from above becomes something like this:

```js
const canvas = document.getElementById("canvas");

if (canvas.getContext) {
  const ctx = canvas.getContext("2d");
  // drawing code here
} else {
  // canvas-unsupported code here
}
```

## A skeleton template

Here is a minimalistic template, which we'll be using as a starting point for later examples.

> [!NOTE]
> It is not good practice to embed a script inside HTML. We do it here to keep the example concise.

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <title>Canvas tutorial</title>
    <style>
      canvas {
        border: 1px solid black;
      }
    </style>
  </head>
  <body>
    <canvas id="canvas" width="150" height="150"></canvas>
    <script>
      function draw() {
        const canvas = document.getElementById("canvas");
        const ctx = canvas.getContext("2d");
      }
      draw();
    </script>
  </body>
</html>
```

The script includes a function called `draw()`, which is executed once the page finishes loading; this is done by putting the script after the main body content. This function, or one like it, could also be called using [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md), [setInterval()](Web-API-Window-setInterval--cb337cff91.md), or the [load](Web-API-Window-load_event--2e859ee927.md) event handler, as long as the page has been loaded first.

At this point, this document should be rendered blank.

## A simple example

To begin, let's take a look at an example that draws two intersecting rectangles, one of which has alpha transparency. We'll explore how this works in more detail in later examples. Update your `script` element content to this:

```html hidden
<canvas id="my-canvas" width="150" height="150"></canvas>
```

```css hidden
canvas {
  border: 1px solid black;
}
```

```js
function draw() {
  const canvas = document.getElementById("my-canvas");
  const ctx = canvas.getContext("2d");

  ctx.fillStyle = "rgb(200 0 0)";
  ctx.fillRect(10, 10, 50, 50);

  ctx.fillStyle = "rgb(0 0 200 / 50%)";
  ctx.fillRect(30, 30, 50, 50);
}
draw();
```

This example looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Basic_usage)

[MDN PreviousNext — Web/API/Canvas_API/Tutorial](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Basic_usage)
