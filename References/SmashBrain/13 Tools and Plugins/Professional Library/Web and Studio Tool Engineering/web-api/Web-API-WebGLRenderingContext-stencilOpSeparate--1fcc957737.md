---
title: 'MDN — WebGLRenderingContext: stencilOpSeparate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOpSeparate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a4c8ff4e9a95aa2b30619b27a926c8625ea8032043cb8778d24d9c84cb29c82f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — WebGLRenderingContext: stencilOpSeparate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: disable() method](Web-API-WebGLRenderingContext-disable--0318c31da4.md) · [WebGLRenderingContext: enable() method](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGLRenderingContext: stencilFunc() method](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md) · [WebGLRenderingContext: stencilFuncSeparate() method](Web-API-WebGLRenderingContext-stencilFuncSeparate--54164ea521.md) · [WebGLRenderingContext: stencilOp() method](Web-API-WebGLRenderingContext-stencilOp--21a79f0b84.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOpSeparate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/stencilopseparate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/stencilopseparate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.stencilOpSeparate`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.stencilOpSeparate()`** method of
the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) sets the front and/or
back-facing stencil test actions.

## Syntax

```js-nolint
stencilOpSeparate(face, fail, zfail, zpass)
```

### Parameters

- `face`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying whether the front and/or back stencil state is
    updated. The possible values are:
    - `gl.FRONT`
    - `gl.BACK`
    - `gl.FRONT_AND_BACK`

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
gl.stencilOpSeparate(gl.FRONT, gl.INCR, gl.DECR, gl.INVERT);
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOpSeparate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilOpSeparate)

## See also

- [WebGLRenderingContext.stencilOp()](Web-API-WebGLRenderingContext-stencilOp--21a79f0b84.md)
- [WebGLRenderingContext.stencilFunc()](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md)
- [WebGLRenderingContext.stencilFuncSeparate()](Web-API-WebGLRenderingContext-stencilFuncSeparate--54164ea521.md)
- [WebGLRenderingContext.stencilMask()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMask)
- [WebGLRenderingContext.stencilMaskSeparate()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMaskSeparate)
