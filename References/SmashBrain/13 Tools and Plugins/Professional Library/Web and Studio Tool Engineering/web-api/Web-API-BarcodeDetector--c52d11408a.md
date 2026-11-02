---
title: MDN — BarcodeDetector
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31d797f79373871c838f8eb9d07f122d432740bf791146bc9ee505f9fa7e5c1b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
upstream_status:
- experimental
---

# MDN — BarcodeDetector

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BarcodeDetector: detect() method](Web-API-BarcodeDetector-detect--a2ea43fd4c.md) · [Barcode Detection API](Web-API-Barcode_Detection_API--03ea25d0f9.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/barcodedetector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/barcodedetector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BarcodeDetector`

## Reference text

*[secure context required]**[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector)

The **`BarcodeDetector`** interface of the [Barcode Detection API](https://developer.mozilla.org/en-US/docs/Web/API/Barcode%20Detection%20API) allows detection of linear and two dimensional barcodes in images.

## Constructors

- [BarcodeDetector.BarcodeDetector()](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/BarcodeDetector) *[experimental]*
  - : Creates and returns a `BarcodeDetector` object, with optional `BarcodeDetectorOptions`.

## Static methods

- [getSupportedFormats()](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/getSupportedFormats_static) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which fulfills with an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of supported [barcode format types](Web-API-Barcode_Detection_API--03ea25d0f9.md).

## Instance methods

- [detect()](Web-API-BarcodeDetector-detect--a2ea43fd4c.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which fulfills with an array of `DetectedBarcode` objects with the following properties:
    - `boundingBox`: A [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly), which returns the dimensions of a rectangle representing the extent of a detected barcode, aligned with the image.
    - `cornerPoints`: The x and y co-ordinates of the four corner points of the detected barcode relative to the image, starting with the top left and working clockwise. This may not be square due to perspective distortions within the image.
    - `format`: The detected barcode format. (For a full list of formats, consult the [supported barcode format](Web-API-Barcode_Detection_API--03ea25d0f9.md)) list.
    - `rawValue`: A string decoded from the barcode data.

## Examples

### Creating A Detector

This example creates a new barcode detector object, with specified supported formats and tests for browser compatibility.

```js
// check compatibility
if (!("BarcodeDetector" in globalThis)) {
  console.log("Barcode Detector is not supported by this browser.");
} else {
  console.log("Barcode Detector supported!");

  // create new detector
  const barcodeDetector = new BarcodeDetector({
    formats: ["code_39", "codabar", "ean_13"],
  });
}
```

### Getting Supported Formats

The following example calls the `getSupportedFormats()` static method and logs the results to the console.

```js
// check supported types
BarcodeDetector.getSupportedFormats().then((supportedFormats) => {
  supportedFormats.forEach((format) => console.log(format));
});
```

### Detect Barcodes

This example uses the `detect()` method to detect the barcodes within the given image. These are iterated over and the barcode data is logged to the console.

```js
barcodeDetector
  .detect(imageEl)
  .then((barcodes) => {
    barcodes.forEach((barcode) => console.log(barcode.rawValue));
  })
  .catch((err) => {
    console.log(err);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector)

## See also

- [barcodefaq.com: A website with information about different barcodes and examples of the different types.](https://www.barcodefaq.com/)
- [Accelerated Shape Detection in Images](https://developer.chrome.com/docs/capabilities/shape-detection#barcodedetector)
