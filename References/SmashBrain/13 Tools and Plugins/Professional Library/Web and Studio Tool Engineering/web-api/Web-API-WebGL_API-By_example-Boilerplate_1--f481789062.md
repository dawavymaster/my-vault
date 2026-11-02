---
title: MDN — Boilerplate 1
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Boilerplate_1
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2b711b917ab55f78ba95ef963cbe47f6b4c5cd37a1a5b2877dbf69d4fc1e1cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — Boilerplate 1

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [Function](../glossary/Glossary-Function--85371a7081.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Boilerplate_1) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/boilerplate_1/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/boilerplate_1/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Boilerplate_1)[MDN PreviousNext — Web/API/WebGL_API/By_example/Canvas_size_and_WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Boilerplate_1)

This example describes repeated pieces of code that will be hidden from now on, as well as defining a JavaScript utility function to make WebGL initialization easier.

## Boilerplate code for setting up WebGL rendering context

By now you are quite used to seeing the same pieces of [HTML](../glossary/Glossary-HTML--e5274ed210.md), [CSS](../glossary/Glossary-CSS--1deefa136a.md), and [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) repeated again and again. So we are going to hide them from now on. This would allow us to focus on the interesting pieces of code that are most relevant for learning [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL).

Specifically, the HTML has a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that contains some descriptive text about the page and may also hold error messages; a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element; and optionally a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md). The CSS contains rules for `body`, `canvas`, and `button`. Any additional non-trivial CSS and HTML will be displayed on the pages of specific examples.

In following examples, we will use a JavaScript helper function, `getRenderingContext()`, to initialize the [WebGL rendering context](Web-API-WebGLRenderingContext--f9f1ffcfc4.md). By now, you should be able to understand what the function does. Basically, it gets the WebGL rendering context from the canvas element, initializes the drawing buffer, clears it black, and returns the initialized context. In case of error, it displays an error message and returns [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md).

Finally, all JavaScript code will run within an immediate function, which is a common JavaScript technique (see [Function](../glossary/Glossary-Function--85371a7081.md)). The function declaration and invocation will also be hidden.

### HTML

```html
<p>[ Some descriptive text about the example. ]</p>
<button>[ Optional button element. ]</button>
<canvas>Your browser does not seem to support HTML canvas.</canvas>
```

### CSS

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
button {
  display: block;
  font-size: inherit;
  margin: auto;
  padding: 0.6em;
}
```

### JavaScript

```js
function getRenderingContext() {
  const canvas = document.querySelector("canvas");
  canvas.width = canvas.clientWidth;
  canvas.height = canvas.clientHeight;
  const gl =
    canvas.getContext("webgl") || canvas.getContext("experimental-webgl");
  if (!gl) {
    const paragraph = document.querySelector("p");
    paragraph.textContent =
      "Failed to get WebGL context. Your browser or device may not support WebGL.";
    return null;
  }
  gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
  gl.clearColor(0.0, 0.0, 0.0, 1.0);
  gl.clear(gl.COLOR_BUFFER_BIT);
  return gl;
}
```

The source code of this example is also available on [GitHub](https://github.com/idofilin/webgl-by-example/tree/master/boilerplate-1).

[MDN PreviousNext — Web/API/WebGL_API/By_example/Canvas_size_and_WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Boilerplate_1)
