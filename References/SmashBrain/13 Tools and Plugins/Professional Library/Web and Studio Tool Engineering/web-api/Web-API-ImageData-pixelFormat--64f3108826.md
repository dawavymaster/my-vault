---
title: 'MDN — ImageData: pixelFormat property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageData/pixelFormat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5fa941d20272522934188bee33c34d017c6166659a3ba9c903752df3875f4faf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
upstream_status:
- experimental
---

# MDN — ImageData: pixelFormat property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: createImageData() method](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) · [CanvasRenderingContext2D: putImageData() method](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md) · [ImageData](Web-API-ImageData--97303801ed.md) · [ImageData: ImageData() constructor](Web-API-ImageData-ImageData--8e42ea59a8.md) · [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) · [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/pixelFormat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/pixelformat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/pixelformat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ImageData.pixelFormat`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/pixelFormat)

The read-only **`ImageData.pixelFormat`** property is a string indicating the pixel format of the image data.

The pixel format can be set during `ImageData` initialization using either the [`ImageData()`](Web-API-ImageData-ImageData--8e42ea59a8.md) constructor or the [`createImageData()`](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) method.

## Value

This property can have the following values:

- `"rgba-unorm8"` representing RGBA with 8 bit per component unsigned normalized format, using a [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md).
- `"rgba-float16"` representing RGBA with 16 bits per component, using a [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md). Floating-point pixel values allow representing colors in arbitrarily wide gamuts and high dynamic range (HDR).

## Examples

### Floating-point pixel data for wide gamuts and high dynamic range (HDR)

Floating-point pixel values allow representing colors in arbitrarily wide gamuts and high dynamic range (HDR). You can set the `pixelFormat` setting to `"rgba-float16"` to use RGBA values with 16 bits per component. This requires the `dataArray` to be a [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md).

```js
let floatArray = new Float16Array(4 * 200 * 200);
let imageData = new ImageData(floatArray, 200, 200, {
  pixelFormat: "rgba-float16",
});
console.log(imageData.pixelFormat); // "rgba-float16"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/pixelFormat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/pixelFormat)

## See also

- [ImageData](Web-API-ImageData--97303801ed.md)
- [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)
- [CanvasRenderingContext2D.createImageData()](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md)
- [CanvasRenderingContext2D.putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md)
