---
title: 'MDN — OES_draw_buffers_indexed: blendEquationiOES() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationiOES
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09f706278971105e2b62bbe98001a953d90bd42f1fccc81f3bd5b275858d4594
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — OES_draw_buffers_indexed: blendEquationiOES() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_draw_buffers_indexed: blendEquationSeparateiOES() method](Web-API-OES_draw_buffers_indexed-blendEquationSeparateiOES--996f622505.md) · [WebGL2RenderingContext: getIndexedParameter() method](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md) · [WebGLRenderingContext: blendEquation() method](Web-API-WebGLRenderingContext-blendEquation--794ee1506f.md) · [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationiOES) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/blendequationioes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/blendequationioes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.OES_draw_buffers_indexed.blendEquationiOES`

## Reference text

The `blendEquationiOES()` method of the `OES_draw_buffers_indexed` WebGL extension sets both the RGB blend and alpha blend equations for a particular draw buffer.

See [OES_draw_buffers_indexed.blendEquationSeparateiOES()](Web-API-OES_draw_buffers_indexed-blendEquationSeparateiOES--996f622505.md) for setting RGB and alpha separately and [WebGLRenderingContext.blendEquation()](Web-API-WebGLRenderingContext-blendEquation--794ee1506f.md) for the WebGL 1 version of this method.

## Syntax

```js-nolint
blendEquationiOES(buf, mode)
```

### Parameters

- `buf`
  - : An integer `i` specifying the draw buffer associated with the constant `gl.DRAW_BUFFERi`, see [WebGL draw buffer constants](Web-API-WebGL_API-Constants--c2c44f0600.md).
- `mode`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying how source and destination colors are combined. Accepts the same enums as the `mode` parameter in [WebGLRenderingContext.blendEquation()](Web-API-WebGLRenderingContext-blendEquation--794ee1506f.md).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `buf` is not a valid value, a `gl.INVALID_VALUE` error is thrown.
- If `mode` is not one of the possible values, a `gl.INVALID_ENUM` error is thrown.

## Examples

### Setting and getting blend equations

You can set the blend equations for the `gl.DRAW_BUFFER0` and `gl.DRAW_BUFFER1` draw buffers like this:

```js
const ext = gl.getExtension("OES_draw_buffers_indexed");

ext.blendEquationiOES(0, gl.FUNC_ADD);
ext.blendEquationiOES(1, gl.FUNC_SUBTRACT);
```

To get the blend equations for the `gl.DRAW_BUFFER0` and `gl.DRAW_BUFFER1` draw buffers, query the `BLEND_EQUATION_RGB` and `BLEND_EQUATION_ALPHA` constants using [WebGL2RenderingContext.getIndexedParameter()](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md):

```js
// For gl.DRAW_BUFFER0
gl.getIndexedParameter(gl.BLEND_EQUATION_RGB, 0);
gl.getIndexedParameter(gl.BLEND_EQUATION_ALPHA, 0);

// For gl.DRAW_BUFFER0
gl.getIndexedParameter(gl.BLEND_EQUATION_RGB, 1);
gl.getIndexedParameter(gl.BLEND_EQUATION_ALPHA, 1);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationiOES)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/blendEquationiOES)

## See also

- [OES_draw_buffers_indexed.blendEquationSeparateiOES()](Web-API-OES_draw_buffers_indexed-blendEquationSeparateiOES--996f622505.md)
- [WebGLRenderingContext.blendEquation()](Web-API-WebGLRenderingContext-blendEquation--794ee1506f.md)
