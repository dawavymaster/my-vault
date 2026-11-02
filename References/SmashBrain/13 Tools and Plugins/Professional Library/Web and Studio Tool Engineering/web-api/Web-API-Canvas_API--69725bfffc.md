---
title: MDN — Canvas API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ce587af770b5243c0383b4501c8ed3af66b534f9d7114b76524888028f7feda
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 587
---

# MDN — Canvas API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: fillRect() method](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md) · [CanvasRenderingContext2D: fillStyle property](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) · [Manipulating video using canvas](Web-API-Canvas_API-Manipulating_video_using_canvas--28e0ba356e.md) · [Canvas tutorial](Web-API-Canvas_API-Tutorial--f44d1b2d4a.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `html.elements.canvas`

## Reference text

[MDN DefaultAPISidebar — Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)

The **Canvas API** provides a means for drawing graphics via [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) and the [HTML](../web-html/Web-HTML--861c0fcac6.md) [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element. Among other things, it can be used for animation, game graphics, data visualization, photo manipulation, and real-time video processing.

The Canvas API largely focuses on 2D graphics. The [WebGL API](Web-API-WebGL_API--9deccaa3de.md), which also uses the `<canvas>` element, draws hardware-accelerated 2D and 3D graphics.

## Accessibility concerns

The `<canvas>` element is just a bitmap and does not provide information about any drawn objects. Text written on canvas can cause legibility issues with users relying on screen magnification. The pixels within a canvas element do not scale and can become blurry with magnification. This is because they are not a vector but letter-shaped collection of pixels. When zooming in on it, the pixels become bigger.

Canvas content is not exposed to accessibility tools like semantic HTML is. In general, you should use canvases like images and avoid using them to render significant content without accessible backing markup.

## Basic example

This simple example draws a green rectangle onto a canvas.

### HTML

```html
<canvas id="canvas"></canvas>
```

### JavaScript

The [Document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md) method gets a reference to the HTML `<canvas>` element. Next, the [HTMLCanvasElement.getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) method gets that element's context—the thing onto which the drawing will be rendered.

The actual drawing is done using the [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface. The [fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) property makes the rectangle green. The [fillRect()](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md) method places its top-left corner at (10, 10), and gives it a size of 150 units wide by 100 tall.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

ctx.fillStyle = "green";
ctx.fillRect(10, 10, 150, 100);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)

## Reference

- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient)
- [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern)
- [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
- [ImageData](Web-API-ImageData--97303801ed.md)
- [TextMetrics](Web-API-TextMetrics--17c197bd54.md)
- [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
- [Path2D](Web-API-Path2D--a278777724.md) *[experimental]*
- [ImageBitmapRenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext) *[experimental]*

> [!NOTE]
> The interfaces related to the `WebGLRenderingContext` are referenced under [WebGL](Web-API-WebGL_API--9deccaa3de.md).

> [!NOTE]
> [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) is also available in web workers.

[CanvasCaptureMediaStreamTrack](https://developer.mozilla.org/en-US/docs/Web/API/CanvasCaptureMediaStreamTrack) is a related interface.

## Guides and tutorials

- [Canvas tutorial](Web-API-Canvas_API-Tutorial--f44d1b2d4a.md)
  - : A comprehensive tutorial covering both the basic usage of the Canvas API and its advanced features.
- [HTML5 Canvas Deep Dive](https://joshondesign.com/p/books/canvasdeepdive/title.html)
  - : A hands-on, book-length introduction to the Canvas API and WebGL.
- [Canvas Handbook](https://bucephalus.org/text/CanvasHandbook/CanvasHandbook.html)
  - : A handy reference for the Canvas API.
- [Manipulating video using canvas](Web-API-Canvas_API-Manipulating_video_using_canvas--28e0ba356e.md)
  - : Combining [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) to manipulate video data in real time.

## Libraries

The Canvas API is extremely powerful, but not always simple to use. The libraries listed below can make the creation of canvas-based projects faster and easier.

- [EaselJS](https://createjs.com/easeljs) is an open-source canvas library that makes creating games, generative art, and other highly graphical experiences easy.
- [Fabric.js](https://www.fabricjs.com/) is an open-source canvas library with SVG parsing capabilities.
- [heatmap.js](https://www.patrick-wied.at/static/heatmapjs/) is an open-source library for creating canvas-based data heat maps.
- [JavaScript InfoVis Toolkit](https://philogb.github.io/jit/) creates interactive data visualizations.
- [Konva.js](https://konvajs.org/) is a 2D canvas library for desktop and mobile applications.
- [p5.js](https://p5js.org/) has a full set of canvas drawing functionality for artists, designers, educators, and beginners.
- [Phaser](https://phaser.io/) is a fast, free and fun open source framework for Canvas and WebGL powered browser games.
- [Pts.js](https://ptsjs.org/) is a library for creative coding and visualization in canvas and SVG.
- [Rekapi](https://github.com/jeremyckahn/rekapi) is an animation key-framing API for Canvas.
- [Scrawl-canvas](https://scrawl.rikweb.org.uk/) is an open-source JavaScript library for creating and manipulating 2D canvas elements.
- The [ZIM](https://zimjs.com/) framework provides conveniences, components, and controls for coding creativity on the canvas — includes accessibility and hundreds of colorful tutorials.
- [Sprig](https://github.com/hackclub/sprig) is a beginner-friendly, open-source, tile-based game development library that uses Canvas.

> [!NOTE]
> See the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) for 2D and 3D libraries that use WebGL.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API)

## See also

- [WebGL](Web-API-WebGL_API--9deccaa3de.md)
