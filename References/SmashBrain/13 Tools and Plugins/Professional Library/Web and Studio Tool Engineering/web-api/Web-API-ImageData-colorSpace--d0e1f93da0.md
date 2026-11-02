---
title: 'MDN — ImageData: colorSpace property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageData/colorSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5091f6ffa55aa7f4135e124804029795acd4d396c238970c0c5c329e066497d0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — ImageData: colorSpace property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: createImageData() method](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) · [CanvasRenderingContext2D: getImageData() method](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) · [HTMLCanvasElement: getContext() method](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) · [ImageData: ImageData() constructor](Web-API-ImageData-ImageData--8e42ea59a8.md) · [WebGLRenderingContext: unpackColorSpace property](Web-API-WebGLRenderingContext-unpackColorSpace--984b38164f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/colorSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/colorspace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/colorspace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ImageData.colorSpace`

## Reference text

*[worker availability: see upstream page]*

The read-only **`ImageData.colorSpace`** property is a string indicating the color space of the image data.

The color space can be set during `ImageData` initialization using either the [`ImageData()`](Web-API-ImageData-ImageData--8e42ea59a8.md) constructor or the [`createImageData()`](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) method.

## Value

This property can have the following values:

- `"srgb"` representing the [sRGB color space](https://en.wikipedia.org/wiki/SRGB).
- `"display-p3"` representing the [display-p3 color space](https://en.wikipedia.org/wiki/DCI-P3).

## Examples

### Getting the color space of canvas image data

The [`getImageData()`](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) method allows you to explicitly request a color space. If it doesn't match the color space the canvas was initialized with, a conversion will be performed.
Use the `colorSpace` property to know which color space your `ImageData` object is in.

```js
const context = canvas.getContext("2d", { colorSpace: "display-p3" });
context.fillStyle = "color(display-p3 0.5 0 0)";
context.fillRect(0, 0, 10, 10);

const p3ImageData = context.getImageData(0, 0, 1, 1);
console.log(p3ImageData.colorSpace); // "display-p3"

const srgbImageData = context.getImageData(0, 0, 1, 1, { colorSpace: "srgb" });
console.log(srgbImageData.colorSpace); // "srgb"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/colorSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/colorSpace)

## See also

- [`CanvasRenderingContext2D.createImageData()`](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md)
- [`CanvasRenderingContext2D.getImageData()`](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md)
- [`colorSpace` setting in `canvas.getContext()`](Web-API-HTMLCanvasElement-getContext--58ccb31395.md)
- Setting WebGL color spaces:
  - [`WebGLRenderingContext.drawingBufferColorSpace`](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawingBufferColorSpace)
  - [`WebGLRenderingContext.unpackColorSpace`](Web-API-WebGLRenderingContext-unpackColorSpace--984b38164f.md)
