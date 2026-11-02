---
title: 'MDN — HTMLCanvasElement: getContext() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/getContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2a0ea01ea57b63c20b4d2254a680f7eb316fb41d8db02e800b0fe3713dc6492d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 878
---

# MDN — HTMLCanvasElement: getContext() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: getContextAttributes() method](Web-API-CanvasRenderingContext2D-getContextAttributes--c251607bef.md) · [CanvasRenderingContext2D: getImageData() method](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [GPUCanvasContext: configure() method](Web-API-GPUCanvasContext-configure--c989ef3099.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/getContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/getcontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/getcontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLCanvasElement.getContext`

## Reference text

The **`HTMLCanvasElement.getContext()`** method returns a drawing context on the canvas, or [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) if the context identifier is not supported, or the canvas has already been set to a different context mode.

Later calls to this method on the same canvas element, with the same `contextType` argument, will always return the same drawing context instance as was returned the first time the method was invoked. It is not possible to get a different drawing context object on a given canvas element.

## Syntax

```js-nolint
getContext(contextType)
getContext(contextType, contextAttributes)
```

### Parameters

- `contextType`
  - : A string containing the context identifier defining the drawing context associated to the canvas. Possible values are:
    - `"2d"`
      - : Creates a [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) object representing a two-dimensional rendering context.
    - `"webgl"` (or `"experimental-webgl"`)
      - : Creates a [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) object representing a three-dimensional rendering context. This context is only available on browsers that implement [WebGL](Web-API-WebGL_API--9deccaa3de.md) version 1 (OpenGL ES 2.0).
    - `"webgl2"`
      - : Creates a [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) object representing a three-dimensional rendering context. This context is only available on browsers that implement [WebGL](Web-API-WebGL_API--9deccaa3de.md) version 2 (OpenGL ES 3.0).
    - `"webgpu"`
      - : Creates a [GPUCanvasContext](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext) object representing a three-dimensional rendering context for WebGPU render pipelines. This context is only available on browsers that implement [The WebGPU API](Web-API-WebGPU_API--c9eb713b36.md).
    - `"bitmaprenderer"`
      - : Creates an [ImageBitmapRenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext) which only provides functionality to replace the content of the canvas with a given [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap).

    > [!NOTE]
    > The identifier `"experimental-webgl"` is used
    > in new implementations of WebGL. These implementations have either not reached
    > test suite conformance, or the graphics drivers on the platform are not yet
    > stable. The [Khronos Group](https://www.khronos.org/) certifies WebGL
    > implementations under certain [conformance rules](https://registry.khronos.org/webgl/sdk/tests/CONFORMANCE_RULES.txt).

- `contextAttributes` *[optional]*
  - : You can use several context attributes when creating your rendering context, for example:

    ```js
    const gl = canvas.getContext("webgl", {
      antialias: false,
      depth: false,
    });
    ```

    2d context attributes:
    - `alpha`
      - : A boolean value that indicates if the canvas contains an alpha channel. If set to `false`, the browser now knows that the backdrop is always opaque, which can speed up drawing of transparent content and images.
    - `colorSpace` *[optional]*
      - : Specifies the color space of the rendering context. Possible values are:
        - `"srgb"` selects the [sRGB color space](https://en.wikipedia.org/wiki/SRGB). This is the default value.
        - `"display-p3"` selects the [display-p3 color space](https://en.wikipedia.org/wiki/DCI-P3).
    - `colorType` *[optional]*
      - : Specifies the color type of the rendering context. Possible values are:
        - `"unorm8"` sets the color channels to 8 bit unsigned values. This is the default value.
        - `"float16"` sets the color channels to 16-bit floating-point values.
    - `desynchronized`
      - : A boolean value that hints the user agent to reduce the latency by desynchronizing the canvas paint cycle from the event loop.
    - `willReadFrequently`
      - : A boolean value that indicates whether or not a lot of read-back operations are planned. This will force the use of a software (instead of hardware accelerated) 2D canvas and can save memory when calling [getImageData()](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) frequently.

    WebGL context attributes:
    - `alpha`
      - : A boolean value that indicates if the canvas contains an alpha buffer.
    - `depth`
      - : A boolean value that indicates that the drawing buffer is requested to have a depth buffer of at least 16 bits.
    - `stencil`
      - : A boolean value that indicates that the drawing buffer is requested to have a stencil buffer of at least 8 bits.
    - `desynchronized`
      - : A boolean value that hints the user agent to reduce the latency by desynchronizing the canvas paint cycle from the event loop.
    - `antialias`
      - : A boolean value that indicates whether or not to perform anti-aliasing if possible.
    - `failIfMajorPerformanceCaveat`
      - : A boolean value that indicates if a context will be created if the system performance is low or if no hardware GPU is available.
    - `powerPreference`
      - : A hint to the user agent indicating what configuration of GPU is suitable for the WebGL context. Possible values are:
        - `"default"`
          - : Let the user agent decide which GPU configuration is most suitable. This is the default value.
        - `"high-performance"`
          - : Prioritizes rendering performance over power consumption.
        - `"low-power"`
          - : Prioritizes power saving over rendering performance.

    - `premultipliedAlpha`
      - : A boolean value that indicates that the page compositor will assume the drawing buffer contains colors with pre-multiplied alpha.
    - `preserveDrawingBuffer`
      - : If the value is true the buffers will not be cleared and will preserve their values until cleared or overwritten by the author.
    - `xrCompatible`
      - : A boolean value that hints to the user agent to use a compatible graphics adapter for an [immersive XR device](Web-API-WebXR_Device_API--c6e2cceb99.md). Setting this synchronous flag at context creation is discouraged; rather call the asynchronous [WebGLRenderingContext.makeXRCompatible()](Web-API-WebGLRenderingContext-makeXRCompatible--1da99b7ca4.md) method the moment you intend to start an XR session.

    > [!NOTE]
    > The WebGPU specification does not define any specific context attributes for `getContext()`. Instead, it provides configuration options via the [GPUCanvasContext.configure()](Web-API-GPUCanvasContext-configure--c989ef3099.md) method.

### Return value

A rendering context which is either a

- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) for `"2d"`,
- [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) for `"webgl"` and `"experimental-webgl"`,
- [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) for `"webgl2"`,
- [GPUCanvasContext](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext) for `"webgpu"`,
- [ImageBitmapRenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext) for `"bitmaprenderer"`.

If the context identifier is not supported, or the canvas has already been set to a different context mode, `null` is returned.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Throws if the canvas has transferred its control to offscreen by calling [HTMLCanvasElement.transferControlToOffscreen()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/transferControlToOffscreen).

## Examples

Given this [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element:

```html
<canvas id="canvas" width="300" height="300"></canvas>
```

You can get a `2d` context of the canvas with the following code:

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
console.log(ctx); // CanvasRenderingContext2D { /* … */ }
```

Now you have the [2D rendering context](Web-API-CanvasRenderingContext2D--5eedd329b2.md) for a canvas and you can draw within it.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/getContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/getContext)

## See also

- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md): Interface used to define the `HTMLCanvasElement.getContext()` method
- [OffscreenCanvas.getContext()](Web-API-OffscreenCanvas-getContext--b77565b267.md)
- [CanvasRenderingContext2D.getContextAttributes()](Web-API-CanvasRenderingContext2D-getContextAttributes--c251607bef.md), [WebGLRenderingContext.getContextAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getContextAttributes)
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md), [ImageBitmapRenderingContext](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmapRenderingContext),
  [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md), [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md), [GPUCanvasContext](https://developer.mozilla.org/en-US/docs/Web/API/GPUCanvasContext): Available rendering contexts
- [DCI-P3 color space](https://en.wikipedia.org/wiki/DCI-P3) on Wikipedia
- [sRGB color space](https://en.wikipedia.org/wiki/SRGB) on Wikipedia
