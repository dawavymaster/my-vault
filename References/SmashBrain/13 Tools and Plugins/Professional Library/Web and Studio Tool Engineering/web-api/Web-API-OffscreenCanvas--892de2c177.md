---
title: MDN — OffscreenCanvas
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3976533b43a942e6f356c3367155cf8de8e642f898cc577ae31d8ca301bd9a26
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 584
---

# MDN — OffscreenCanvas

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.OffscreenCanvas`

## Reference text

*[worker availability: see upstream page]*

When using the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element or the [Canvas API](Web-API-Canvas_API--69725bfffc.md), rendering, animation, and user interaction usually happen on the main execution thread of a web application.
The computation relating to canvas animations and rendering can have a significant impact on application performance.

The **`OffscreenCanvas`** interface provides a canvas that can be rendered off screen, decoupling the DOM and the Canvas API so that the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element is no longer entirely dependent on the DOM.
Rendering operations can also be run inside a [worker](Web-API-Web_Workers_API--375311b38e.md) context, allowing you to run some tasks in a separate thread and avoid heavy work on the main thread.

`OffscreenCanvas` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas)

## Constructors

- [OffscreenCanvas()](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/OffscreenCanvas)
  - : `OffscreenCanvas` constructor. Creates a new `OffscreenCanvas` object.

## Instance properties

- [OffscreenCanvas.height](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/height)
  - : The height of the offscreen canvas.
- [OffscreenCanvas.width](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/width)
  - : The width of the offscreen canvas.

## Instance methods

- [OffscreenCanvas.getContext()](Web-API-OffscreenCanvas-getContext--b77565b267.md)
  - : Returns a drawing context for the offscreen canvas, or [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) if the context identifier is not supported, or the offscreen canvas has already been set to a different context mode.
- [OffscreenCanvas.convertToBlob()](Web-API-OffscreenCanvas-convertToBlob--349cc4bc98.md)
  - : Creates a [Blob](Web-API-Blob--ebae84163e.md) object representing the image contained in the canvas.
- [OffscreenCanvas.transferToImageBitmap()](Web-API-OffscreenCanvas-transferToImageBitmap--c97c2e61b5.md)
  - : Creates an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap) object from the most recently rendered image of the `OffscreenCanvas`. See its reference for important notes on managing this [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap).

## Events

_Inherits events from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [`contextlost`](Web-API-OffscreenCanvas-contextlost_event--f748d7f92b.md)
  - : Fired if the browser detects that an [`OffscreenCanvasRenderingContext2D`](Web-API-OffscreenCanvasRenderingContext2D--649d555c1f.md) context is lost.
- [`contextrestored`](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/contextrestored_event)
  - : Fired if the browser successfully restores an [`OffscreenCanvasRenderingContext2D`](Web-API-OffscreenCanvasRenderingContext2D--649d555c1f.md) context.

## Examples

### Synchronous display of frames produced by an `OffscreenCanvas`

One way to use the `OffscreenCanvas` API is to use a rendering context that has been obtained from an `OffscreenCanvas` object to generate new frames. Once a new frame has finished rendering in this context, the [transferToImageBitmap()](Web-API-OffscreenCanvas-transferToImageBitmap--c97c2e61b5.md) method can be called to save the most recent rendered image. This method returns an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap) object, which can be used in a variety of Web APIs and also in a second canvas without creating a transfer copy.

To display the `ImageBitmap`, you can use an [ImageBitmapRenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext) context, which can be created by calling `canvas.getContext("bitmaprenderer")` on a (visible) canvas element. This context only provides functionality to replace the canvas's contents with the given `ImageBitmap`. A call to [ImageBitmapRenderingContext.transferFromImageBitmap()](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext/transferFromImageBitmap) with the previously rendered and saved `ImageBitmap` from the OffscreenCanvas, will display the `ImageBitmap` on the canvas and transfer its ownership to the canvas. A single `OffscreenCanvas` may transfer frames into an arbitrary number of other `ImageBitmapRenderingContext` objects.

Given these two [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) elements

```html
<canvas id="one"></canvas> <canvas id="two"></canvas>
```

the following code will provide the rendering using `OffscreenCanvas` as described above.

```js
const one = document.getElementById("one").getContext("bitmaprenderer");
const two = document.getElementById("two").getContext("bitmaprenderer");

const offscreen = new OffscreenCanvas(256, 256);
const gl = offscreen.getContext("webgl");

// Perform some drawing for the first canvas using the gl context
const bitmapOne = offscreen.transferToImageBitmap();
one.transferFromImageBitmap(bitmapOne);

// Perform some more drawing for the second canvas
const bitmapTwo = offscreen.transferToImageBitmap();
two.transferFromImageBitmap(bitmapTwo);
```

### Asynchronous display of frames produced by an `OffscreenCanvas`

Another way to use the `OffscreenCanvas` API, is to call [transferControlToOffscreen()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/transferControlToOffscreen) on a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element, either on a [worker](Web-API-Web_Workers_API--375311b38e.md) or the main thread, which will return an `OffscreenCanvas` object from an [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) object from the main thread. Calling [getContext()](Web-API-OffscreenCanvas-getContext--b77565b267.md) will then obtain a rendering context from that `OffscreenCanvas`.

The `main.js` script (main thread) may look like this:

```js
const htmlCanvas = document.getElementById("canvas");
const offscreen = htmlCanvas.transferControlToOffscreen();

const worker = new Worker("offscreen-canvas.js");
worker.postMessage({ canvas: offscreen }, [offscreen]);
```

While the `offscreen-canvas.js` script (worker thread) can look like this:

```js
onmessage = (evt) => {
  const canvas = evt.data.canvas;
  const gl = canvas.getContext("webgl");
  // Perform some drawing using the gl context
};
```

It's also possible to use [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) in workers:

```js
onmessage = (evt) => {
  const canvas = evt.data.canvas;
  const gl = canvas.getContext("webgl");

  function render(time) {
    // Perform some drawing using the gl context
    requestAnimationFrame(render);
  }
  requestAnimationFrame(render);
};
```

For a full example, see the [OffscreenCanvas example source](https://github.com/mdn/dom-examples/tree/main/web-workers/offscreen-canvas-worker) on GitHub or run the [OffscreenCanvas example live](https://mdn.github.io/dom-examples/web-workers/offscreen-canvas-worker/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas)

## See also

- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [OffscreenCanvasRenderingContext2D](Web-API-OffscreenCanvasRenderingContext2D--649d555c1f.md)
- [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
- [ImageBitmapRenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext)
- [HTMLCanvasElement.transferControlToOffscreen()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/transferControlToOffscreen)
- [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md)
- [WebGL Off the Main Thread – Mozilla Hacks](https://hacks.mozilla.org/2016/01/webgl-off-the-main-thread/) (2016)
