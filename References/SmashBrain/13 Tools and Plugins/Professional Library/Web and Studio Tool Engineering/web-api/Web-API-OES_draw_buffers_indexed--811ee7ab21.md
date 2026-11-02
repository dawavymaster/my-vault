---
title: MDN — OES_draw_buffers_indexed
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e5891ffd660dc2cacbda051cc2c68782f3750e45bf7cbb080ff8e82e822e01e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — OES_draw_buffers_indexed

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_draw_buffers_indexed: blendEquationSeparateiOES() method](Web-API-OES_draw_buffers_indexed-blendEquationSeparateiOES--996f622505.md) · [OES_draw_buffers_indexed: blendEquationiOES() method](Web-API-OES_draw_buffers_indexed-blendEquationiOES--484be77707.md) · [OES_draw_buffers_indexed: blendFuncSeparateiOES() method](Web-API-OES_draw_buffers_indexed-blendFuncSeparateiOES--8d36ad2eb6.md) · [OES_draw_buffers_indexed: blendFunciOES() method](Web-API-OES_draw_buffers_indexed-blendFunciOES--b68c5d9a0c.md) · [OES_draw_buffers_indexed: colorMaskiOES() method](Web-API-OES_draw_buffers_indexed-colorMaskiOES--1e932c7bdb.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_draw_buffers_indexed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.OES_draw_buffers_indexed`

## Reference text

The **`OES_draw_buffers_indexed`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and enables the use of different blend options when writing to multiple color buffers simultaneously.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is only available to [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts.

## Instance methods

- [OES_draw_buffers_indexed.blendEquationiOES()](Web-API-OES_draw_buffers_indexed-blendEquationiOES--484be77707.md)
  - : Sets both the RGB and alpha blend equations for a particular draw buffer.
- [OES_draw_buffers_indexed.blendEquationSeparateiOES()](Web-API-OES_draw_buffers_indexed-blendEquationSeparateiOES--996f622505.md)
  - : Sets the RGB and alpha blend equations separately for a particular draw buffer.
- [OES_draw_buffers_indexed.blendFunciOES()](Web-API-OES_draw_buffers_indexed-blendFunciOES--b68c5d9a0c.md)
  - : Defines which function is used when blending pixels for a particular draw buffer.
- [OES_draw_buffers_indexed.blendFuncSeparateiOES()](Web-API-OES_draw_buffers_indexed-blendFuncSeparateiOES--8d36ad2eb6.md)
  - : Defines which function is used when blending pixels for RGB and alpha components separately for a particular draw buffer.
- [OES_draw_buffers_indexed.colorMaskiOES()](Web-API-OES_draw_buffers_indexed-colorMaskiOES--1e932c7bdb.md)
  - : Sets which color components to enable or to disable when drawing or rendering for a particular draw buffer.
- [OES_draw_buffers_indexed.disableiOES()](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/disableiOES)
  - : Disables blending for a particular draw buffer.
- [OES_draw_buffers_indexed.enableiOES()](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed/enableiOES)
  - : Enables blending for a particular draw buffer.

## Examples

### Using the `OES_draw_buffers_indexed` extension

Enable the extension with a call to [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension).

```js
const ext = gl.getExtension("OES_draw_buffers_indexed");
```

You can now enable blending, set blending equation, blending function, and color mask for a particular draw buffer.

```js
// For gl.DRAW_BUFFER0
ext.enableiOES(gl.BLEND, 0);
ext.blendEquationiOES(0, gl.FUNC_ADD);
ext.blendFunciOES(0, gl.ONE, gl.ONE);
ext.colorMaskiOES(0, 1, 0, 0, 0);

// For gl.DRAW_BUFFER1
ext.enableiOES(gl.BLEND, 1);
ext.blendEquationSeparateiOES(1, gl.FUNC_ADD, gl.FUNC_SUBTRACT);
ext.blendFuncSeparateiOES(
  1,
  gl.SRC_ALPHA,
  gl.ONE_MINUS_SRC_ALPHA,
  gl.ZERO,
  gl.ZERO,
);
ext.colorMaskiOES(1, 0, 1, 0, 0);
```

To retrieve settings for a particular draw buffer, use [WebGL2RenderingContext.getIndexedParameter()](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md).

```js
// For gl.DRAW_BUFFER0
gl.getIndexedParameter(gl.BLEND_EQUATION_RGB, 0);
gl.getIndexedParameter(gl.BLEND_EQUATION_ALPHA, 0);
gl.getIndexedParameter(gl.BLEND_SRC_RGB, 0);
gl.getIndexedParameter(gl.BLEND_SRC_ALPHA, 0);
gl.getIndexedParameter(gl.BLEND_DST_RGB, 0);
gl.getIndexedParameter(gl.BLEND_DST_ALPHA, 0);
gl.getIndexedParameter(gl.COLOR_WRITEMASK, 0);

// For gl.DRAW_BUFFER1
gl.getIndexedParameter(gl.BLEND_EQUATION_RGB, 1);
gl.getIndexedParameter(gl.BLEND_EQUATION_ALPHA, 1);
gl.getIndexedParameter(gl.BLEND_SRC_RGB, 1);
gl.getIndexedParameter(gl.BLEND_SRC_ALPHA, 1);
gl.getIndexedParameter(gl.BLEND_DST_RGB, 1);
gl.getIndexedParameter(gl.BLEND_DST_ALPHA, 1);
gl.getIndexedParameter(gl.COLOR_WRITEMASK, 1);
```

You can use [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) to see how many draw buffers are available.

```js
const maxDrawBuffers = gl.getParameter(gl.MAX_DRAW_BUFFERS);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_draw_buffers_indexed)
