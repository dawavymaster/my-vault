---
title: 'MDN — DedicatedWorkerGlobalScope: cancelAnimationFrame() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/cancelAnimationFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d2aac31de11d6dd481da8c19de56b24b9b31f48ef415b867d43825373d4c07c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — DedicatedWorkerGlobalScope: cancelAnimationFrame() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [DedicatedWorkerGlobalScope: requestAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [Window](Web-API-Window--0813be973f.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/cancelAnimationFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/cancelanimationframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/cancelanimationframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DedicatedWorkerGlobalScope.cancelAnimationFrame`

## Reference text

*[worker availability: see upstream page]*

The **`cancelAnimationFrame()`** method of the [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) interface cancels an animation frame request previously scheduled through a call to [requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md).

Calling the `cancelAnimationFrame()` method requires the current worker to have an associated owner [window](Web-API-Window--0813be973f.md). That means that the current worker must be created by [window](Web-API-Window--0813be973f.md) or by a dedicated worker that also has an associated owner [window](Web-API-Window--0813be973f.md).

## Syntax

```js-nolint
cancelAnimationFrame(handle)
```

### Parameters

- `handle`
  - : The ID value returned by a call to [requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md); the call must have been made in the same worker.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the method is not supported by the current worker.

## Examples

Here's a complete example showing how to use `requestAnimationFrame()` in a dedicated worker with an `OffscreenCanvas`.

The HTML should contain:

```html
<canvas width="100" height="100"></canvas>
```

It should link to the following JavaScript:

```js
const worker = new Worker("worker.js");

// Transfer canvas control to the worker
const offscreenCanvas = document
  .querySelector("canvas")
  .transferControlToOffscreen();

// Start the animation
worker.postMessage(
  {
    type: "start",
    canvas: offscreenCanvas,
  },
  [offscreenCanvas],
);

// Stop the animation after 5 seconds
setTimeout(() => {
  worker.postMessage({
    type: "stop",
  });
}, 5000);
```

**worker.js:**

```js
let ctx;
let pos = 0;
let animationId;
let isRunning = false;
let lastTime = 0;

function draw(currentTime) {
  if (!isRunning) return;

  // Calculate delta time for smooth animation
  if (lastTime === 0) lastTime = currentTime;
  const deltaTime = (currentTime - lastTime) / 1000;
  lastTime = currentTime;

  // Clear and draw the moving rectangle
  ctx.clearRect(0, 0, 100, 100);
  ctx.fillRect(pos, 0, 10, 10);
  pos += 50 * deltaTime; // Move 50 pixels per second

  // Loop the animation
  if (pos > 100) pos = -10;

  animationId = self.requestAnimationFrame(draw);
}

self.addEventListener("message", (e) => {
  if (e.data.type === "start") {
    const transferredCanvas = e.data.canvas;
    ctx = transferredCanvas.getContext("2d");
    isRunning = true;
    lastTime = 0;
    animationId = self.requestAnimationFrame(draw);
  }
  if (e.data.type === "stop") {
    isRunning = false;
    if (animationId) {
      self.cancelAnimationFrame(animationId);
    }
  }
});
```

On the main thread, we start by transferring the control of a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element to an [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md), using [HTMLCanvasElement.transferControlToOffscreen()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/transferControlToOffscreen) and send a message to `"start"` its work to the worker, with the offscreen canvas.

In the worker file (`worker.js`), we handle the animation logic. When receiving the `"start"` message, the worker starts the animation, moving the rectangle from left to right. Upon reception of a `"stop"` message, it will stop the animation.

Finally, the main thread can send a `"stop"` message to the worker to stop the animation after a delay, allowing the animation to be visible before stopping.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/cancelAnimationFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/cancelAnimationFrame)

## See also

- [DedicatedWorkerGlobalScope.requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md)
- [Window.cancelAnimationFrame()](https://developer.mozilla.org/en-US/docs/Web/API/Window/cancelAnimationFrame)
