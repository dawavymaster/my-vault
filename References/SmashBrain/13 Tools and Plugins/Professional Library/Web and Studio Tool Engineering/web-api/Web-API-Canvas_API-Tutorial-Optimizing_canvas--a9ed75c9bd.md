---
title: MDN — Optimizing canvas
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1a74106c472062dd44163a0527bbe9de74973b47ff3572ae0334c9b14ab6853
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 558
---

# MDN — Optimizing canvas

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: clearRect() method](Web-API-CanvasRenderingContext2D-clearRect--4364053a5a.md) · [CanvasRenderingContext2D: drawImage() method](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) · [CanvasRenderingContext2D: fillRect() method](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md) · [CanvasRenderingContext2D: shadowBlur property](Web-API-CanvasRenderingContext2D-shadowBlur--b772634d32.md) · [Drawing text](Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md) · [HTMLCanvasElement: getContext() method](Web-API-HTMLCanvasElement-getContext--58ccb31395.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/optimizing_canvas/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/optimizing_canvas/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas) [MDN PreviousNext — Web/API/Canvas_API/Tutorial/Pixel_manipulation_with_canvas](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas)

The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element is one of the most widely used tools for rendering 2D graphics on the web. However, when websites and apps push the Canvas API to its limits, performance begins to suffer. This article provides suggestions for optimizing your use of the canvas element to ensure that your graphics perform well.

## Performance tips

The following is a collection of tips to improve canvas performance.

### Pre-render similar primitives or repeating objects on an offscreen canvas

If you find yourself repeating some of the same drawing operations on each animation frame, consider offloading them to an offscreen canvas. You can then render the offscreen image to your primary canvas as often as needed, without unnecessarily repeating the steps needed to generate it in the first place.

```js
myCanvas.offscreenCanvas = document.createElement("canvas");
myCanvas.offscreenCanvas.width = myCanvas.width;
myCanvas.offscreenCanvas.height = myCanvas.height;

myCanvas.getContext("2d").drawImage(myCanvas.offscreenCanvas, 0, 0);
```

### Avoid floating-point coordinates and use integers instead

Sub-pixel rendering occurs when you render objects on a canvas without whole values.

```js
ctx.drawImage(myImage, 0.3, 0.5);
```

This forces the browser to do extra calculations to create the anti-aliasing effect. To avoid this, make sure to round all co-ordinates used in calls to [drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) using [Math.floor()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-floor--5db194fd60.md), for example.

### Don't scale images in `drawImage`

Cache various sizes of your images on an offscreen canvas when loading as opposed to constantly scaling them in [drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md).

### Use multiple layered canvases for complex scenes

In your application, you may find that some objects need to move or change frequently, while others remain relatively static. A possible optimization in this situation is to layer your items using multiple `<canvas>` elements.

For example, let's say you have a game with a UI on top, the gameplay action in the middle, and a static background on the bottom. In this case, you could split your game into three `<canvas>` layers. The UI would change only upon user input, the gameplay layer would change with every new frame, and the background would remain generally unchanged.

```html
<div id="stage">
  <canvas id="ui-layer" width="480" height="320"></canvas>
  <canvas id="game-layer" width="480" height="320"></canvas>
  <canvas id="background-layer" width="480" height="320"></canvas>
</div>
```

```css
#stage {
  width: 480px;
  height: 320px;
  position: relative;
  border: 2px solid black;
}

canvas {
  position: absolute;
}
#ui-layer {
  z-index: 3;
}
#game-layer {
  z-index: 2;
}
#background-layer {
  z-index: 1;
}
```

### Use plain CSS for large background images

If you have a static background image, you can draw it onto a plain [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element using the CSS [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) property and position it under the canvas. This will negate the need to render the background to the canvas on every tick.

### Scaling canvas using CSS transforms

[CSS transforms](../web-css/Web-CSS-Guides-Transforms-Using--ad5981b56f.md) are faster since they use the GPU. The best case is to not scale the canvas, or have a smaller canvas and scale up rather than a bigger canvas and scale down.

```js
const scaleX = window.innerWidth / canvas.width;
const scaleY = window.innerHeight / canvas.height;

const scaleToFit = Math.min(scaleX, scaleY);
const scaleToCover = Math.max(scaleX, scaleY);

stage.style.transformOrigin = "0 0"; // Scale from top left
stage.style.transform = `scale(${scaleToFit})`;
```

### Turn off transparency

If your application uses canvas and doesn't need a transparent backdrop, set the `alpha` option to `false` when creating a drawing context with [HTMLCanvasElement.getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md). This information can be used internally by the browser to optimize rendering.

```js
const ctx = canvas.getContext("2d", { alpha: false });
```

### Scaling for high resolution displays

You may find that canvas items appear blurry on higher-resolution displays. While many solutions may exist, a simple first step is to scale the canvas size up and down simultaneously, using its attributes, styling, and its context's scale.

```js
// Get the DPR and size of the canvas
const dpr = window.devicePixelRatio;
const rect = canvas.getBoundingClientRect();

// Set the "actual" size of the canvas
canvas.width = rect.width * dpr;
canvas.height = rect.height * dpr;

// Scale the context to ensure correct drawing operations
ctx.scale(dpr, dpr);

// Set the "drawn" size of the canvas
canvas.style.width = `${rect.width}px`;
canvas.style.height = `${rect.height}px`;
```

### More tips

- Batch canvas calls together. For example, draw a polyline instead of multiple separate lines.
- Avoid unnecessary canvas state changes.
- Render screen differences only, not the whole new state.
- Avoid the [shadowBlur](Web-API-CanvasRenderingContext2D-shadowBlur--b772634d32.md) property whenever possible.
- Avoid [text rendering](Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md) whenever possible.
- Try different ways to clear the canvas ([clearRect()](Web-API-CanvasRenderingContext2D-clearRect--4364053a5a.md) vs. [fillRect()](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md) vs. resizing the canvas).
- With animations, use [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) instead of [setInterval()](Web-API-Window-setInterval--cb337cff91.md).
- Be careful with heavy physics libraries.

[MDN PreviousNext — Web/API/Canvas_API/Tutorial/Pixel_manipulation_with_canvas](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas)
