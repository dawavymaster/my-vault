---
title: MDN — Basic scissoring
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Basic_scissoring
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27914aa4bb8d1ef36f062a68debeb9acab118c53d77eb2d3effcf29180a8ae97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 438
---

# MDN — Basic scissoring

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [WebGLRenderingContext: enable() method](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) · [WebGLRenderingContext: scissor() method](Web-API-WebGLRenderingContext-scissor--ddb6412538.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Basic_scissoring) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/basic_scissoring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/basic_scissoring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Basic_scissoring)[MDN PreviousNext — Web/API/WebGL_API/By_example/Color_masking](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Basic_scissoring)

In this example, we see how to draw rectangles and squares using WebGL scissoring operations. Scissoring establishes a clipping region outside which drawing will not occur.

## Clearing the drawing buffer when scissoring applies

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Basic_scissoring)

This is a demonstration of a rendering with [scissor()](Web-API-WebGLRenderingContext-scissor--ddb6412538.md).

Although the [clear()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clear) drawing command writes the clear color (set by [clearColor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clearColor)) to all pixels in the drawing buffer, [scissor()](Web-API-WebGLRenderingContext-scissor--ddb6412538.md) defines a mask that only allows pixels inside the specified rectangular area to be updated.

This is a good opportunity to talk about the difference between pixels and _fragments_. A pixel is a picture element (in practice, a point) on the screen, or a single element of the drawing buffer, that area in memory that holds your pixel data (such as [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) color components). A _fragment_ refers to the pixel while it is being handled by the [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL) pipeline.

The reason for this distinction is that fragment color (and other fragment values, such as depth) may be manipulated and changed several times during graphics operations before finally being written to the screen. We have already seen how fragment color changes during graphics operations, by applying [color masking](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/colorMask). In other cases, the fragments may be discarded altogether (so the pixel value is not updated), or it may interact with the already existing pixel value (such as when doing color blending for non-opaque elements in the scene).

Here we see another example of the distinction between fragments and pixels. Scissoring is a distinct stage in the [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL)/[OpenGL](https://developer.mozilla.org/en-US/docs/Glossary/OpenGL) graphics pipeline (it occurs after color clearing, but before color masking). Before the actual pixels are updated, fragments must go through the scissor test. If the fragments pass the scissor test, they continue down the graphics pipeline, and the corresponding pixels are updated on the screen. If they fail the test, they are immediately discarded, no further processing occurs, and pixels are not updated. Because only fragments within the specified rectangular area successfully pass the scissor test, only pixels inside that area are updated, and we get a rectangle on the screen.

The scissoring stage of the pipeline is disabled by default. We enable it here using the [enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) method (you will also use `enable()` to activate many other features of WebGL; hence, the use of the `SCISSOR_TEST` constant as an argument in this case). This again demonstrates the typical order of commands in [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL). We first tweak WebGL state. In this case, enabling the scissor test and establishing a rectangular mask. Only when the WebGL state has been satisfactorily tweaked, we execute the drawing command (in this case, `clear()`) that starts the processing of fragments down the graphics pipeline.

```html
<p>Result of scissoring.</p>
<canvas>Your browser does not seem to support HTML canvas.</canvas>
```

```css
body {
  text-align: center;
}
canvas {
  display: block;
  width: 280px;
  height: 210px;
  margin: auto;
  padding: 0;
  border: none;
  background-color: black;
}
```

```js
const paragraph = document.querySelector("p");
const canvas = document.querySelector("canvas");

// The following two lines set the size (in CSS pixels) of
// the drawing buffer to be identical to the size of the
// canvas HTML element, as determined by CSS.
canvas.width = canvas.clientWidth;
canvas.height = canvas.clientHeight;

const gl = canvas.getContext("webgl");
gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);

// Enable scissoring operation and define the position and
// size of the scissoring area.
gl.enable(gl.SCISSOR_TEST);
gl.scissor(40, 20, 60, 130);

// Clear the drawing buffer solid yellow.
gl.clearColor(1.0, 1.0, 0.0, 1.0);
gl.clear(gl.COLOR_BUFFER_BIT);
```

The source code of this example is also available on [GitHub](https://github.com/idofilin/webgl-by-example/tree/master/basic-scissoring).

[MDN PreviousNext — Web/API/WebGL_API/By_example/Color_masking](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Basic_scissoring)
