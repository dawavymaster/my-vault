---
title: 'MDN — OES_draw_buffers_indexed: blendEquationSeparateiOES() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationSeparateiOES
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c23949aa203e30ea482dc6fe995677ae658f77fdd23d542eb878982c43c60f0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — OES_draw_buffers_indexed: blendEquationSeparateiOES() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_draw_buffers_indexed](Web-API-OES_draw_buffers_indexed--811ee7ab21.md) · [OES_draw_buffers_indexed: blendEquationiOES() method](Web-API-OES_draw_buffers_indexed-blendEquationiOES--484be77707.md) · [WebGL2RenderingContext: getIndexedParameter() method](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md) · [WebGLRenderingContext: blendEquationSeparate() method](Web-API-WebGLRenderingContext-blendEquationSeparate--89e032bb6d.md) · [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationSeparateiOES) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/blendequationseparateioes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/blendequationseparateioes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.OES_draw_buffers_indexed.blendEquationSeparateiOES`

## Reference text

The `blendEquationSeparateiOES()` method of the [OES_draw_buffers_indexed](Web-API-OES_draw_buffers_indexed--811ee7ab21.md) WebGL extension sets the RGB and alpha blend equations separately for a particular draw buffer.

See [OES_draw_buffers_indexed.blendEquationiOES()](Web-API-OES_draw_buffers_indexed-blendEquationiOES--484be77707.md) for setting RGB and alpha together and [WebGLRenderingContext.blendEquationSeparate()](Web-API-WebGLRenderingContext-blendEquationSeparate--89e032bb6d.md) for the WebGL 1 version of this method.

## Syntax

```js-nolint
blendEquationSeparateiOES(buf, modeRGB, modeAlpha)
```

### Parameters

- `buf`
  - : An integer `i` specifying the draw buffer associated with the constant `gl.DRAW_BUFFERi`, see [WebGL draw buffer constants](Web-API-WebGL_API-Constants--c2c44f0600.md).
- `modeRGB`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying how source and destination RGB color components are combined. Accepts the same enums as the `modeRGB` parameter in [WebGLRenderingContext.blendEquationSeparate()](Web-API-WebGLRenderingContext-blendEquationSeparate--89e032bb6d.md).
- `modeAlpha`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying how source and destination alpha color components are combined. Accepts the same enums as the `modeAlpha` parameter in [WebGLRenderingContext.blendEquationSeparate()](Web-API-WebGLRenderingContext-blendEquationSeparate--89e032bb6d.md).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `buf` is not a valid value, a `gl.INVALID_VALUE` error is thrown.
- If `modeRGB` or `modeAlpha` are not set to one of the possible values, a `gl.INVALID_ENUM` error is thrown.

## Examples

### Setting and getting blend equations

The following sets the blend equations for the draw buffers `gl.DRAW_BUFFER0` (call where `buf` is 0) and `gl.DRAW_BUFFER1` (call where `buf` is 1).

```js
const ext = gl.getExtension("OES_draw_buffers_indexed");

ext.blendEquationSeparateiOES(0, gl.FUNC_ADD, gl.FUNC_SUBTRACT);
ext.blendEquationSeparateiOES(1, gl.FUNC_ADD, gl.FUNC_SUBTRACT);
```

To get the blend equations for `gl.DRAW_BUFFER0` and `gl.DRAW_BUFFER1`, query the `BLEND_EQUATION_RGB` and `BLEND_EQUATION_ALPHA` constants using [WebGL2RenderingContext.getIndexedParameter()](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md):

```js
// For gl.DRAW_BUFFER0
gl.getIndexedParameter(gl.BLEND_EQUATION_RGB, 0);
gl.getIndexedParameter(gl.BLEND_EQUATION_ALPHA, 0);

// for gl.DRAW_BUFFER1
gl.getIndexedParameter(gl.BLEND_EQUATION_RGB, 1);
gl.getIndexedParameter(gl.BLEND_EQUATION_ALPHA, 1);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationSeparateiOES)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationSeparateiOES)

## See also

- [OES_draw_buffers_indexed.blendEquationiOES()](Web-API-OES_draw_buffers_indexed-blendEquationiOES--484be77707.md)
- [WebGLRenderingContext.blendEquationSeparate()](Web-API-WebGLRenderingContext-blendEquationSeparate--89e032bb6d.md)
