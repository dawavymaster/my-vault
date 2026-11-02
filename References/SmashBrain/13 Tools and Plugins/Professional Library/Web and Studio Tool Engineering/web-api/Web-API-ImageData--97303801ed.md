---
title: MDN — ImageData
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86e638fab5bb89858030caff7862459ae6eaa7f3b0389f09c1f7b7c093413531
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — ImageData

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: createImageData() method](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) · [CanvasRenderingContext2D: getImageData() method](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) · [CanvasRenderingContext2D: putImageData() method](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [ImageData: ImageData() constructor](Web-API-ImageData-ImageData--8e42ea59a8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ImageData`

## Reference text

*[worker availability: see upstream page]*

The **`ImageData`** interface represents the underlying pixel data of an area of a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.

It is created using the [ImageData()](Web-API-ImageData-ImageData--8e42ea59a8.md) constructor or creator methods on the [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) object associated with a canvas: [createImageData()](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) and [getImageData()](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md). It can also be used to set a part of the canvas by using [putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md).

## Constructors

- [ImageData()](Web-API-ImageData-ImageData--8e42ea59a8.md)
  - : Creates an `ImageData` object from a given [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md) or [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) and the size of the image it contains. If no array is given, it creates an image of a transparent black rectangle. Note that this is the most common way to create such an object in workers as [createImageData()](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) is not available there.

## Instance properties

- [ImageData.data](Web-API-ImageData-data--1bd91fe72b.md) *[read-only]*
  - : A [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md) or [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) representing a one-dimensional array containing the data in the RGBA order. The order goes by rows from the top-left pixel to the bottom-right.
- [ImageData.colorSpace](Web-API-ImageData-colorSpace--d0e1f93da0.md) *[read-only]*
  - : A string indicating the color space of the image data.
- [ImageData.height](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/height) *[read-only]*
  - : An `unsigned long` representing the actual height, in pixels, of the `ImageData`.
- [ImageData.width](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/width) *[read-only]*
  - : An `unsigned long` representing the actual width, in pixels, of the `ImageData`.
- [ImageData.pixelFormat](Web-API-ImageData-pixelFormat--64f3108826.md) *[read-only]* *[experimental]*
  - : A string indicating the format to use for the `ImageData`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData)

## See also

- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element and its associated interface, [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md).
