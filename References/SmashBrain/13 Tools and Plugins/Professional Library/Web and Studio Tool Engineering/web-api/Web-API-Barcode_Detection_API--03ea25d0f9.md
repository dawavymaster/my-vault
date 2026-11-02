---
title: MDN — Barcode Detection API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64ab2890d36920fb3a0b6a1bd222e114e7351a3cbfc17865ee44ea1e1f9b3527
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1031
upstream_status:
- experimental
---

# MDN — Barcode Detection API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BarcodeDetector](Web-API-BarcodeDetector--c52d11408a.md) · [BarcodeDetector: detect() method](Web-API-BarcodeDetector-detect--a2ea43fd4c.md) · [Blob](Web-API-Blob--ebae84163e.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/barcode_detection_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/barcode_detection_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.BarcodeDetector`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — Barcode Detection API](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)

The Barcode Detection API detects linear and two-dimensional barcodes in images.

## Concepts and usage

Support for barcode recognition within web apps unlocks a variety of use cases through supported barcode formats. QR codes can be used for online payments, web navigation or establishing social media connections, Aztec codes can be used to scan boarding passes and shopping apps can use EAN or UPC barcodes to compare prices of physical items.

Detection is achieved through the [detect()](Web-API-BarcodeDetector-detect--a2ea43fd4c.md) method, which takes an image object; it can be one of these objects:
a [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md),
a [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement),
a [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md),
a [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md),
an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap),
an [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md),
a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md),
a [Blob](Web-API-Blob--ebae84163e.md),
or an [ImageData](Web-API-ImageData--97303801ed.md).
Optional parameters can be passed to the [BarcodeDetector](Web-API-BarcodeDetector--c52d11408a.md) constructor to provide hints on which barcode formats to detect.

### Supported barcode formats

The Barcode Detection API supports the following barcode formats:

<table class="no-markdown">
  <thead>
    <tr>
      <th>Format</th>
      <th>Description</th>
      <th>Image</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>aztec</td>
      <td>
        A square two-dimensional matrix following iso24778 and with a square
        bullseye pattern at their center, thus resembling an Aztec pyramid. Does
        not require a surrounding blank zone.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>code_128</td>
      <td>
        A linear (one-dimensional), bidirectionally-decodable, self-checking
        barcode following iso15417 and able to encode all 128 characters of
        [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) (hence the naming).
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>code_39</td>
      <td>
        A linear (one-dimensional), self-checking barcode following iso16388. It
        is a discrete and variable-length barcode type.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>code_93</td>
      <td>
        A linear, continuous symbology with a variable length following bc5. It
        offers a larger information density than Code 128 and the visually
        similar Code 39. Code 93 is used primarily by Canada Post to encode
        supplementary delivery information.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>codabar</td>
      <td>
        A linear barcode representing characters 0-9, A-D and symbols - . $ / +
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>data_matrix</td>
      <td>
        An orientation-independent two-dimensional barcode composed of black and
        white modules arranged in either a square or rectangular pattern
        following iso16022.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>ean_13</td>
      <td>
        A linear barcode based on the UPC-A standard and defined in iso15420.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>ean_8</td>
      <td>A linear barcode defined in iso15420 and derived from EAN-13.</td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>itf</td>
      <td>
        A continuous, self-checking, bidirectionally decodable barcode. It will
        always encode 14 digits.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>pdf417</td>
      <td>
        A continuous two-dimensional barcode symbology format with multiple rows
        and columns. It's bi-directionally decodable and uses the iso15438
        standard.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>qr_code</td>
      <td>
        A two-dimensional barcode that uses the iso18004 standard. The
        information encoded can be text, URL or other data.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>upc_a</td>
      <td>
        One of the most common linear barcode types and is widely applied to
        retail in the United States. Defined in iso15420, it represents digits
        by strips of bars and spaces, each digit being associated to a unique
        pattern of 2 bars and 2 spaces, both of variable width. UPC-A can encode
        12 digits that are uniquely assigned to each trade item, and it's
        technically a subset of EAN-13 (UPC-A codes are represented in EAN-13
        with the first character set to 0).
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>upc_e</td>
      <td>
        A variation of UPC-A defined in iso15420, compressing out unnecessary
        zeros for a more compact barcode.
      </td>
      <td>
        [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)
      </td>
    </tr>
    <tr>
      <td>unknown</td>
      <td>
        This value is used by the platform to signify that it does not know or
        specify which barcode format is being detected or supported.
      </td>
      <td></td>
    </tr>
  </tbody>
</table>

You can check for formats supported by the user agent via the [getSupportedFormats()](https://developer.mozilla.org/en-US/docs/Web/API/BarcodeDetector/getSupportedFormats_static) method.

## Interfaces

- [BarcodeDetector](Web-API-BarcodeDetector--c52d11408a.md) *[experimental]*
  - : The `BarcodeDetector` interface of the Barcode Detection API allows detection of linear and two dimensional barcodes in images.

## Examples

### Creating A Detector

This example tests for browser compatibility and creates a new barcode detector object, with specified supported formats.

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

The following example calls the `getSupportedFormats()` method and logs the results to the console.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Barcode_Detection_API)

## See also

- [barcodefaq.com: A website with information about different barcodes and examples of the different types.](https://www.barcodefaq.com/)
- [The Shape Detection API: a picture is worth a thousand words, faces, and barcodes](https://developer.chrome.com/docs/capabilities/shape-detection#barcodedetector)
