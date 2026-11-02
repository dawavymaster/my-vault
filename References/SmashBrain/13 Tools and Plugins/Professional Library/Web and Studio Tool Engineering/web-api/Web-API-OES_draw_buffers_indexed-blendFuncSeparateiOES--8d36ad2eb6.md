---
title: 'MDN — OES_draw_buffers_indexed: blendFuncSeparateiOES() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendFuncSeparateiOES
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aec64ed994cdda45cdb29843c2b2cfc602daeddfdd1d0880da160da54fe92088
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — OES_draw_buffers_indexed: blendFuncSeparateiOES() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_draw_buffers_indexed](Web-API-OES_draw_buffers_indexed--811ee7ab21.md) · [OES_draw_buffers_indexed: blendFunciOES() method](Web-API-OES_draw_buffers_indexed-blendFunciOES--b68c5d9a0c.md) · [WebGL2RenderingContext: getIndexedParameter() method](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md) · [WebGLRenderingContext: blendFuncSeparate() method](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md) · [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendFuncSeparateiOES) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/blendfuncseparateioes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/blendfuncseparateioes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.OES_draw_buffers_indexed.blendFuncSeparateiOES`

## Reference text

The `blendFuncSeparateiOES()` method of the [OES_draw_buffers_indexed](Web-API-OES_draw_buffers_indexed--811ee7ab21.md) WebGL extension defines which function is used when blending pixels for RGB and alpha components separately for a particular draw buffer.

See [OES_draw_buffers_indexed.blendFunciOES()](Web-API-OES_draw_buffers_indexed-blendFunciOES--b68c5d9a0c.md) for setting RGB and alpha together and [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md) for the WebGL 1 version of this method.

## Syntax

```js-nolint
blendFuncSeparateiOES(buf, srcRGB, dstRGB, srcAlpha, dstAlpha)
```

### Parameters

- `buf`
  - : An integer `i` specifying the draw buffer associated with the constant `gl.DRAW_BUFFERi`, see [WebGL draw buffer constants](Web-API-WebGL_API-Constants--c2c44f0600.md).
- `srcRGB`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying a multiplier for the red, green and blue (RGB) source blending factors. Accepts the same enums as the `srcRGB` parameter in [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md).
- `dstRGB`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying a multiplier for the red, green and blue (RGB) destination blending factors. Accepts the same enums as the `dstRGB` parameter in [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md).
- `srcAlpha`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying a multiplier for the alpha source blending factor. Accepts the same enums as the `srcAlpha` parameter in [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md).
- `dstAlpha`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying a multiplier for the alpha destination blending factor. Accepts the same enums as the `srcAlpha` parameter in [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `buf` is not a valid value, a `gl.INVALID_VALUE` error is thrown.
- If `srcRGB`, `dstRGB`, `srcAlpha` or `dstAlpha` are not one of the possible values, a `gl.INVALID_ENUM` error is thrown.
- The same blending limitations as for [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md) apply: If a constant color and a constant alpha value are used together as source and destination factors, a `gl.INVALID_ENUM` error is thrown.

## Examples

### Setting and getting blend functions

The following sets the blend functions for the draw buffers `gl.DRAW_BUFFER0` (call where `buf` is 0) and `gl.DRAW_BUFFER1` (call where `buf` is 1).

```js
const ext = gl.getExtension("OES_draw_buffers_indexed");

ext.blendFuncSeparateiOES(0, gl.ONE, gl.ONE, gl.ZERO, gl.ZERO);
ext.blendFuncSeparateiOES(
  1,
  gl.SRC_ALPHA,
  gl.ONE_MINUS_SRC_ALPHA,
  gl.ZERO,
  gl.ZERO,
);
```

To get the blend functions for the `gl.DRAW_BUFFER0` and `gl.DRAW_BUFFER1` draw buffers, query the `BLEND_SRC_RGB`, `BLEND_SRC_ALPHA`, `BLEND_DST_RGB`, and `BLEND_DST_ALPHA` constants using [WebGL2RenderingContext.getIndexedParameter()](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md):

```js
// For gl.DRAW_BUFFER0
gl.getIndexedParameter(gl.BLEND_SRC_RGB, 0);
gl.getIndexedParameter(gl.BLEND_SRC_ALPHA, 0);
gl.getIndexedParameter(gl.BLEND_DST_RGB, 0);
gl.getIndexedParameter(gl.BLEND_DST_ALPHA, 0);

// For gl.DRAW_BUFFER0
gl.getIndexedParameter(gl.BLEND_SRC_RGB, 1);
gl.getIndexedParameter(gl.BLEND_SRC_ALPHA, 1);
gl.getIndexedParameter(gl.BLEND_DST_RGB, 1);
gl.getIndexedParameter(gl.BLEND_DST_ALPHA, 1);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendFuncSeparateiOES)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendFuncSeparateiOES)

## See also

- [OES_draw_buffers_indexed.blendFunciOES()](Web-API-OES_draw_buffers_indexed-blendFunciOES--b68c5d9a0c.md)
- [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md)
