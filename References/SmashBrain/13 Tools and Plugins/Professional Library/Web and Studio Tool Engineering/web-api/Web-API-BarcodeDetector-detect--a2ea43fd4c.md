---
title: 'MDN — BarcodeDetector: detect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/detect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 40c922c86db93cbb4817d63bf82550d84d6569234cd396d9528aefe53f4db972
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
upstream_status:
- experimental
---

# MDN — BarcodeDetector: detect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BarcodeDetector](Web-API-BarcodeDetector--c52d11408a.md) · [Barcode Detection API](Web-API-Barcode_Detection_API--03ea25d0f9.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/detect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/barcodedetector/detect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/barcodedetector/detect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BarcodeDetector.detect`

## Reference text

*[secure context required]**[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/detect)

The **`detect()`** method of the
[BarcodeDetector](Web-API-BarcodeDetector--c52d11408a.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which fulfills
with an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of detected barcodes within an image.

## Syntax

```js-nolint
detect(imageBitmapSource)
```

### Parameters

- `imageBitmapSource`
  - : Receives an image source as a parameter. This can be a [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md), a [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement), a [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md), a [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md), an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap), an [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md), a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md), a [Blob](Web-API-Blob--ebae84163e.md) of type image or an [ImageData](Web-API-ImageData--97303801ed.md) object.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which fulfills with an array of
`DetectedBarcode` objects with the following properties:

- `boundingBox`
  - : A [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly), which returns the
    dimensions of a rectangle representing the extent of a detected barcode, aligned with
    the image.
- `cornerPoints`
  - : The x and y co-ordinates of the four corner points of the
    detected barcode relative to the image, starting with the top left and working
    clockwise. This may not be square due to perspective distortions within the image.
- `format`
  - : The detected barcode format. (For a full list of formats see
    the [supported barcode format](Web-API-Barcode_Detection_API--03ea25d0f9.md)).
- `rawValue`
  - : A string decoded from the barcode data.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if no parameter is specified or the `type` is not that of an `ImageBitmapSource`.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `imageBitmapSource` has an origin and is not the same as the document's origin, or if the `imageBitmapSource` is a [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) and its [origin-clean](https://html.spec.whatwg.org/multipage/canvas.html#concept-canvas-origin-clean) flag is set to `false`.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `imageBitmapSource` is an [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) and is not fully decoded or decoding failed, or is an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) and its [readyState](Web-API-HTMLMediaElement-readyState--7d8b248341.md) is `HAVE_NOTHING` or `HAVE_METADATA`.

## Examples

This example uses the `detect()` method to detect the barcodes within the
given image. These are iterated over and the barcode data is logged to the console.

```js
barcodeDetector
  .detect(imageEl)
  .then((barcodes) => {
    barcodes.forEach((barcode) => console.log(barcode.rawValue));
  })
  .catch((err) => {
    console.error(err);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/detect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/detect)
