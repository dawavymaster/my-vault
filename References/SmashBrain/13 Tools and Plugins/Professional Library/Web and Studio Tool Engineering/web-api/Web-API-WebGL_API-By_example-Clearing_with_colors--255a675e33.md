---
title: MDN — Clearing with colors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Clearing_with_colors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7120dcc92eb6a9040127761d8c46e6a3387955ab7e7993d317b470cfb5df1d11
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
---

# MDN — Clearing with colors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Clearing_with_colors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/clearing_with_colors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/clearing_with_colors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Clearing_with_colors)[MDN PreviousNext — Web/API/WebGL_API/By_example/Detect_WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Clearing_with_colors)

An example showing how to clear a WebGL rendering context to a solid color.

## Clearing the WebGL context with a solid color

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Clearing_with_colors)

The simplest graphical [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL) program. Set up the [rendering context](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and then just clear it solid green. Note that [CSS](../glossary/Glossary-CSS--1deefa136a.md) sets the background color of the canvas to black, so when the canvas turns green we know that [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL)'s magic has worked.

In addition, you may notice that clearing the drawing buffer with a solid color is a two-stage process. First, we set the clear color to green, using the method [clearColor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clearColor). This only changes some internal state of [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL), but does not draw anything yet. Next, we actually do the drawing by calling the [clear()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clear) method. This is typical of how drawing is done with WebGL. There is only a handful of methods for actual drawing (`clear()` is one of them). All other methods are for setting and querying WebGL state variables (such as the clear color).

There are many "dials" and "switches" that affect drawing with [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL). The clear color is just the first of many you will get to know. This is why [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL)/[OpenGL](https://developer.mozilla.org/en-US/docs/Glossary/OpenGL) is often called a _state machine_. By tweaking those "dials" and "switches" you can modify the internal state of the WebGL machine, which in turn changes how input (in this case, a clear command) translates into output (in this case, all pixels are set to green).

Finally, we note that color in WebGL is usually in [RGBA](../glossary/Glossary-RGB--2c5cf715e5.md) format, that is four numerical components for red, green, blue and alpha (opacity). Therefore, `clearColor()` takes four arguments.

```html
<p>A very simple WebGL program that shows some color.</p>
<!-- Text within a canvas element is displayed
    only if canvas is not supported. -->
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
// References to the document elements.
const paragraph = document.querySelector("p");
const canvas = document.querySelector("canvas");

// Getting the WebGL rendering context.
const gl = canvas.getContext("webgl");

paragraph.textContent = "Congratulations! Your browser supports WebGL.";
gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
// Set the clear color to darkish green.
gl.clearColor(0.0, 0.5, 0.0, 1.0);
// Clear the context with the newly set color. This is
// the function call that actually does the drawing.
gl.clear(gl.COLOR_BUFFER_BIT);
```

The source code of this example is also available on [GitHub](https://github.com/idofilin/webgl-by-example/tree/master/clearing-with-colors).

[MDN PreviousNext — Web/API/WebGL_API/By_example/Detect_WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Clearing_with_colors)
