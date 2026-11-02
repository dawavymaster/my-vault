---
title: 'MDN — WebGL2RenderingContext: unpackColorSpace property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/unpackColorSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f047063d1738f61862bfc91ddf8375bc9e32c6b39d35d5f104147811e557cdc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — WebGL2RenderingContext: unpackColorSpace property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [ImageData](Web-API-ImageData--97303801ed.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/unpackColorSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/unpackcolorspace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/unpackcolorspace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.WebGL2RenderingContext.unpackColorSpace`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.unpackColorSpace`** property specifies the color space to convert to when importing textures. Along with the default (`srgb`), the `display-p3` color space can be used.

Texture image sources can be the following:

- [`ImageBitmap`](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
- [`ImageData`](Web-API-ImageData--97303801ed.md)
- [`HTMLImageElement`](Web-API-HTMLImageElement--8230010f7f.md)
- [`HTMLCanvasElement`](Web-API-HTMLCanvasElement--11b3b2db7c.md)
- [`HTMLVideoElement`](Web-API-HTMLVideoElement--58d89a788e.md)
- [`OffscreenCanvas`](Web-API-OffscreenCanvas--892de2c177.md)
- [`VideoFrame`](Web-API-VideoFrame--d42de6f1b7.md)

Textures are imported using the [`WebGLRenderingContext.texImage2D()`](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md) and [`WebGLRenderingContext.texSubImage2D()`](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md) methods and conversion to the specified `unpackColorSpace` color space happens during import.

Note that this doesn't apply to [`HTMLImageElement`](Web-API-HTMLImageElement--8230010f7f.md) when the `UNPACK_COLORSPACE_CONVERSION_WEBGL` pixel storage parameter is set to `NONE`.

## Value

This property can have the following values:

- `"srgb"` selects the [sRGB color space](https://en.wikipedia.org/wiki/SRGB). This is the default value.
- `"display-p3"` selects the [display-p3 color space](https://en.wikipedia.org/wiki/DCI-P3).

If an invalid value is specified, then the value of `unpackColorSpace` will remain unchanged.

## Examples

### Converting sRGB ImageData to display-p3 in a texture

```js
const canvas = document.getElementById("canvas");
const gl = canvas.getContext("webgl");

gl.drawingBufferColorSpace = "display-p3";
gl.unpackColorSpace = "display-p3";

// Some sRGB ImageData
// Will be converted from sRGB to Display P3
const imageData = new ImageData(data, 32, 32);

const tex = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, tex);
gl.texImage2D(
  gl.TEXTURE_2D,
  0,
  gl.RGBA,
  width,
  height,
  0,
  gl.RGBA,
  gl.UNSIGNED_BYTE,
  imageData,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/unpackColorSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/unpackColorSpace)

## See also

- [`WebGL2RenderingContext.drawingBufferColorSpace`](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawingBufferColorSpace)
