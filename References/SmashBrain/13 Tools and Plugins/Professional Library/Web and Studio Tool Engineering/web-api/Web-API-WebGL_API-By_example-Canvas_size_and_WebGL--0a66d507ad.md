---
title: MDN — Canvas size and WebGL
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Canvas_size_and_WebGL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 949a9bc4d0e5401c84cb6b94ab2c51f044788744b99f8725b3fa5e18fe2eacab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — Canvas size and WebGL

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLCanvasElement: height property](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md) · [HTMLCanvasElement: width property](Web-API-HTMLCanvasElement-width--c8662724ad.md) · [WebGLRenderingContext: scissor() method](Web-API-WebGLRenderingContext-scissor--ddb6412538.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Canvas_size_and_WebGL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/canvas_size_and_webgl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/canvas_size_and_webgl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Canvas_size_and_WebGL)[MDN PreviousNext — Web/API/WebGL_API/By_example/Basic_scissoring](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Canvas_size_and_WebGL)

This WebGL example explores the effect of setting (or not setting) the canvas size to its element size in [CSS](../glossary/Glossary-CSS--1deefa136a.md) pixels, as it appears in the browser window.

## Effect of canvas size on rendering with WebGL

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Canvas_size_and_WebGL)

With [scissor()](Web-API-WebGLRenderingContext-scissor--ddb6412538.md) and [clear()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clear) we can demonstrate how the WebGL drawing buffer is affected by the size of the canvas.

The size of the first canvas is set to the styled [Element](Web-API-Element--269bf6482f.md) size, determined by [CSS](../glossary/Glossary-CSS--1deefa136a.md). This is done by assigning the [width](Web-API-HTMLCanvasElement-width--c8662724ad.md) and [height](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md) properties of the canvas to the values of the [clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth) and [clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight) properties, respectively.

In contrast, no such assignment is done for the second canvas. The internal [width](Web-API-HTMLCanvasElement-width--c8662724ad.md) and [height](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md) properties of the canvas remain at default values, which are different than the actual size of the canvas [Element](Web-API-Element--269bf6482f.md) in the browser window.

The effect is clearly visible when using [scissor()](Web-API-WebGLRenderingContext-scissor--ddb6412538.md) and [clear()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clear) to draw a square in the center of the canvas, by specifying its position and size in pixels. In the first canvas, we get the desired result. In the second, the square has the wrong shape, size, and position.

```html
<p>Compare the two canvases.</p>
<canvas>Your browser does not seem to support HTML canvas.</canvas>
<canvas>Your browser does not seem to support HTML canvas.</canvas>
```

```css
body {
  text-align: center;
}
canvas {
  display: inline-block;
  width: 120px;
  height: 80px;
  margin: auto;
  padding: 0;
  border: none;
  background-color: black;
}
```

```js
const [firstCanvas, secondCanvas] = document.getElementsByTagName("canvas");
firstCanvas.width = firstCanvas.clientWidth;
firstCanvas.height = firstCanvas.clientHeight;
[firstCanvas, secondCanvas].forEach((canvas) => {
  const gl = canvas.getContext("webgl");
  gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
  gl.enable(gl.SCISSOR_TEST);
  gl.scissor(30, 10, 60, 60);
  gl.clearColor(1.0, 1.0, 0.0, 1.0);
  gl.clear(gl.COLOR_BUFFER_BIT);
});
```

The source code of this example is also available on [GitHub](https://github.com/idofilin/webgl-by-example/tree/master/canvas-size-and-webgl).

[MDN PreviousNext — Web/API/WebGL_API/By_example/Basic_scissoring](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Canvas_size_and_WebGL)
