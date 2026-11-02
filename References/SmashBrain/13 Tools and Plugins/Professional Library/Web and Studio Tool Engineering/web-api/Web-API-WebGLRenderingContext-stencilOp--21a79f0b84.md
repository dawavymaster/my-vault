---
title: 'MDN — WebGLRenderingContext: stencilOp() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOp
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 079c5e56aa20fd7312587ace0bcd0552ee144c4b4b4b3dfef7e662086d7509aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
---

# MDN — WebGLRenderingContext: stencilOp() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: disable() method](Web-API-WebGLRenderingContext-disable--0318c31da4.md) · [WebGLRenderingContext: enable() method](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGLRenderingContext: stencilFunc() method](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md) · [WebGLRenderingContext: stencilFuncSeparate() method](Web-API-WebGLRenderingContext-stencilFuncSeparate--54164ea521.md) · [WebGLRenderingContext: stencilOpSeparate() method](Web-API-WebGLRenderingContext-stencilOpSeparate--1fcc957737.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOp) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/stencilop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/stencilop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.stencilOp`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.stencilOp()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) sets both the front and back-facing
stencil test actions.

## Syntax

```js-nolint
stencilOp(fail, zfail, zpass)
```

### Parameters

- `fail`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the function to use when the stencil test fails.
    The default value is `gl.KEEP`.
- `zfail`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the function to use when the stencil test passes,
    but the depth test fails. The default value is `gl.KEEP`.
- `zpass`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the function to use when both the stencil test
    and the depth test pass, or when the stencil test passes and there is no depth buffer
    or depth testing is disabled. The default value is `gl.KEEP`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Constants

- `gl.KEEP`
  - : Keeps the current value.
- `gl.ZERO`
  - : Sets the stencil buffer value to 0.
- `gl.REPLACE`
  - : Sets the stencil buffer value to the reference value as specified by
    [WebGLRenderingContext.stencilFunc()](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md).
- `gl.INCR`
  - : Increments the current stencil buffer value. Clamps to the maximum representable
    unsigned value.
- `gl.INCR_WRAP`
  - : Increments the current stencil buffer value. Wraps stencil buffer value to zero when
    incrementing the maximum representable unsigned value.
- `gl.DECR`
  - : Decrements the current stencil buffer value. Clamps to 0.
- `gl.DECR_WRAP`
  - : Decrements the current stencil buffer value. Wraps stencil buffer value to the
    maximum representable unsigned value when decrementing a stencil buffer value of 0.
- `gl.INVERT`
  - : Inverts the current stencil buffer value bitwise.

## Examples

The stencil testing is disabled by default. To enable or disable stencil testing, use
the [enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) and
[disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md) methods with the argument
`gl.STENCIL_TEST`.

```js
gl.enable(gl.STENCIL_TEST);
gl.stencilOp(gl.INCR, gl.DECR, gl.INVERT);
```

To get the current information about stencil and depth pass or fail, query the
following constants with [getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md).

```js
gl.getParameter(gl.STENCIL_FAIL);
gl.getParameter(gl.STENCIL_PASS_DEPTH_PASS);
gl.getParameter(gl.STENCIL_PASS_DEPTH_FAIL);
gl.getParameter(gl.STENCIL_BACK_FAIL);
gl.getParameter(gl.STENCIL_BACK_PASS_DEPTH_PASS);
gl.getParameter(gl.STENCIL_BACK_PASS_DEPTH_FAIL);
gl.getParameter(gl.STENCIL_BITS);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOp)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOp)

## See also

- [WebGLRenderingContext.stencilOpSeparate()](Web-API-WebGLRenderingContext-stencilOpSeparate--1fcc957737.md)
- [WebGLRenderingContext.stencilFunc()](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md)
- [WebGLRenderingContext.stencilFuncSeparate()](Web-API-WebGLRenderingContext-stencilFuncSeparate--54164ea521.md)
- [WebGLRenderingContext.stencilMask()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMask)
- [WebGLRenderingContext.stencilMaskSeparate()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMaskSeparate)
