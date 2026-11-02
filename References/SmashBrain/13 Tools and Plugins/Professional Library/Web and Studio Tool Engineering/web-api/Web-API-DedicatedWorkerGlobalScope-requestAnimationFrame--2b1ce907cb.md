---
title: 'MDN — DedicatedWorkerGlobalScope: requestAnimationFrame() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/requestAnimationFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e8386c1050eb0841aee0084cfc4feda2575862f34ec46f6b11fa0d8e58f4ec8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 530
---

# MDN — DedicatedWorkerGlobalScope: requestAnimationFrame() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [DedicatedWorkerGlobalScope: cancelAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-cancelAnimationFrame--62cf442169.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [Performance: now() method](Web-API-Performance-now--d52a9670c0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/requestAnimationFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/requestanimationframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/requestanimationframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DedicatedWorkerGlobalScope.requestAnimationFrame`

## Reference text

*[worker availability: see upstream page]*

The **`requestAnimationFrame()`** method of the [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) interface tells the browser you wish to perform an animation frame request and call a user-supplied callback function before the next repaint.

The frequency of calls to the callback function will generally match the display refresh rate. The most common refresh rate is 60 Hz, (60 cycles/frames per second), though 75 Hz, 120 Hz, and 144 Hz are also widely used. `requestAnimationFrame()` calls are paused in most browsers when running in background tabs or hidden [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s, to improve performance and battery life.

A call to the `requestAnimationFrame()` method schedules only one single call to the callback function. If you want to animate another frame, your callback function must call `requestAnimationFrame()` again.

> [!WARNING]
> Be sure always to use the first argument (or some other method for getting the current time) to calculate how much the animation will progress in a frame — **otherwise, the animation will run faster on high refresh-rate screens**. For ways to do that, see the examples below.

Calling the `requestAnimationFrame()` method requires the current worker to have an associated owner [window](Web-API-Window--0813be973f.md). That means that the current worker must be created by [window](Web-API-Window--0813be973f.md) or by a dedicated worker that also has an associated owner [window](Web-API-Window--0813be973f.md).

## Syntax

```js-nolint
requestAnimationFrame(callback)
```

### Parameters

- `callback`
  - : The function to call when it's time to update your animation for the next repaint. This callback function is passed a single argument:
    - `timestamp`
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the end time of the previous frame's rendering (based on the number of milliseconds since [time origin](Web-API-Performance-timeOrigin--5950c71a45.md)). The timestamp is a decimal number, in milliseconds, but with a minimal precision of 1 millisecond. The timestamp value is also similar to calling [performance.now()](Web-API-Performance-now--d52a9670c0.md) at the start of the callback function, but it is never the same value.

        When multiple callbacks queued by `requestAnimationFrame()` begin to fire in a single frame, each receives the same timestamp even though time has passed during the computation of every previous callback's workload.

### Return value

A `long` integer value that is the request ID uniquely identifying the entry
in the callback list. This is a non-zero value, but you may not make any other
assumptions about it. You can pass this value to
[cancelAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-cancelAnimationFrame--62cf442169.md) to cancel the refresh callback request, the cancel action must have been made in the same worker.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/requestAnimationFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/requestAnimationFrame)

## See also

- [DedicatedWorkerGlobalScope.cancelAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-cancelAnimationFrame--62cf442169.md)
- [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md)
