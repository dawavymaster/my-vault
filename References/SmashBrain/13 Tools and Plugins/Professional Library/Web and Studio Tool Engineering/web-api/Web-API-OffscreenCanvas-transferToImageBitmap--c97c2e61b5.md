---
title: 'MDN — OffscreenCanvas: transferToImageBitmap() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/transferToImageBitmap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3c38243ccb2ee63e707bf0f3a8f169302be53bbf121c7bf962d1c710b8f16711
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — OffscreenCanvas: transferToImageBitmap() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: drawImage() method](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [OffscreenCanvas: getContext() method](Web-API-OffscreenCanvas-getContext--b77565b267.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/transferToImageBitmap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/transfertoimagebitmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/transfertoimagebitmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.OffscreenCanvas.transferToImageBitmap`

## Reference text

*[worker availability: see upstream page]*

The **`transferToImageBitmap()`** method of the [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) interface creates an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap) object from the most recently rendered image of the `OffscreenCanvas`. The image in the `OffscreenCanvas` is replaced with a new blank image for subsequent rendering.

If you only need to copy the current `OffscreenCanvas` content into another canvas, use that canvas context's [CanvasRenderingContext2D.drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) method with the `OffscreenCanvas` as input.

## Syntax

```js-nolint
transferToImageBitmap()
```

### Parameters

None.

### Return value

A newly-allocated [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Throws if:
    - the canvas has transferred to another context scope, such as a worker
    - the canvas context mode has not been set by calling [OffscreenCanvas.getContext()](Web-API-OffscreenCanvas-getContext--b77565b267.md).

## Description

This `ImageBitmap` references a potentially large graphics resource, and to ensure your web application remains robust, it is important to avoid allocating too many of these resources at any point in time. For this reason it is important to ensure that the `ImageBitmap` is either _consumed_ or _closed_.

As described in the [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) examples, passing this `ImageBitmap` to [ImageBitmapRenderingContext.transferFromImageBitmap()](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext/transferFromImageBitmap) _consumes_ the `ImageBitmap` object; it no longer references the underlying graphics resource, and cannot be passed to any other web APIs.

If your goal is to pass the `ImageBitmap` to other web APIs which do not consume it - for example, [CanvasRenderingContext2D.drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) - then you should _close_ it when you're done with it by calling [ImageBitmap.close()](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap/close). Don't simply drop the JavaScript reference to the `ImageBitmap`; doing so will keep its graphics resource alive until the next time the garbage collector runs.

If you call `transferToImageBitmap()` and don't intend to pass it to [ImageBitmapRenderingContext.transferFromImageBitmap()](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext/transferFromImageBitmap), consider whether you need to call `transferToImageBitmap()` at all. Many web APIs which accept `ImageBitmap` also accept `OffscreenCanvas` as an argument, including [CanvasRenderingContext2D.drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md).

## Examples

```js
const offscreen = new OffscreenCanvas(256, 256);
const gl = offscreen.getContext("webgl");

// Perform some drawing using the gl context

offscreen.transferToImageBitmap();
// ImageBitmap { width: 256, height: 256 }

// Either:
// Pass this `ImageBitmap` to `ImageBitmapRenderingContext.transferFromImageBitmap`
// or:
// Use the `ImageBitmap` with other web APIs, and call `ImageBitmap.close()`!
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/transferToImageBitmap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/transferToImageBitmap)

## See also

- The interface defining this method, [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
- [ImageBitmapRenderingContext.transferFromImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext/transferFromImageBitmap)
