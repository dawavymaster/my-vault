---
title: 'MDN — WebGLRenderingContext: readPixels() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/readPixels
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b047d5bed686815110f7ac3b65849bd1852325813bebcb7f79380f668b5b621
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 325
---

# MDN — WebGLRenderingContext: readPixels() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [JavaScript typed arrays](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/readPixels) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/readpixels/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/readpixels/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.readPixels`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.readPixels()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) reads a block of pixels from a
specified rectangle of the current color framebuffer into a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) object.

## Syntax

```js-nolint
// WebGL1:
readPixels(x, y, width, height, format, type, pixels)

// WebGL2:
readPixels(x, y, width, height, format, type, offset)
readPixels(x, y, width, height, format, type, pixels)
readPixels(x, y, width, height, format, type, pixels, dstOffset)
```

### Parameters

- `x`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the first horizontal pixel that is read from the
    lower left corner of a rectangular block of pixels.
- `y`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the first vertical pixel that is read from the
    lower left corner of a rectangular block of pixels.
- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the rectangle.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the rectangle.
- `format`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the format of the pixel data. Possible values:
    - `gl.ALPHA`
      - : Discards the red, green and blue components and reads the
        alpha component.
    - `gl.RGB`
      - : Discards the alpha components and reads the red, green and
        blue components.
    - `gl.RGBA`
      - : Red, green, blue and alpha components are read from the
        color buffer.

    WebGL2 adds
    - `gl.RED`
    - `gl.RG`
    - `gl.RED_INTEGER`
    - `gl.RG_INTEGER`
    - `gl.RGB_INTEGER`
    - `gl.RGBA_INTEGER`

- `type`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the data type of the pixel data. Possible values:
    - `gl.UNSIGNED_BYTE`
    - `gl.UNSIGNED_SHORT_5_6_5`
    - `gl.UNSIGNED_SHORT_4_4_4_4`
    - `gl.UNSIGNED_SHORT_5_5_5_1`
    - `gl.FLOAT`

    WebGL2 adds
    - `gl.BYTE`
    - `gl.UNSIGNED_INT_2_10_10_10_REV`
    - `gl.HALF_FLOAT`
    - `gl.SHORT`
    - `gl.UNSIGNED_SHORT`
    - `gl.INT`
    - `gl.UNSIGNED_INT`
    - `gl.UNSIGNED_INT_10F_11F_11F_REV`
    - `gl.UNSIGNED_INT_5_9_9_9_REV`

- `pixels`
  - : An object to read data into. The array type must
    match the type of the `type` parameter:
    - [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) for `gl.UNSIGNED_BYTE`.
    - [Uint16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md) for `gl.UNSIGNED_SHORT_5_6_5`,
      `gl.UNSIGNED_SHORT_4_4_4_4`, or `gl.UNSIGNED_SHORT_5_5_5_1`.
    - [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) for `gl.FLOAT`.

- `dstOffset` *[optional]*
  - : Offset. Defaults to 0.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- A `gl.INVALID_ENUM` error is thrown if `format` or
  `type` is not an accepted value.
- A `gl.INVALID_OPERATION` error is thrown if
  - `type` is `gl.UNSIGNED_SHORT_5_6_5` and
    `format` is not `gl.RGB`.
  - `type` is `gl.UNSIGNED_SHORT_4_4_4_4` and
    `format` is not `gl.RGBA`.
  - `type` does not match the typed array type of `pixels`.

- A `gl.INVALID_FRAMEBUFFER_OPERATION` error is thrown if the currently
  bound framebuffer is not framebuffer complete.

## Examples

```js
const canvas = document.getElementById("canvas");
const gl = canvas.getContext("webgl");
const pixels = new Uint8Array(
  gl.drawingBufferWidth * gl.drawingBufferHeight * 4,
);
gl.readPixels(
  0,
  0,
  gl.drawingBufferWidth,
  gl.drawingBufferHeight,
  gl.RGBA,
  gl.UNSIGNED_BYTE,
  pixels,
);
console.log(pixels); // Uint8Array
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/readPixels)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/readPixels)

## See also

- [Typed Arrays](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md)
