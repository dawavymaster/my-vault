---
title: 'MDN — WebGLRenderingContext: stencilFuncSeparate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilFuncSeparate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 52333e59d5ba4a369442b0d82f6407f9f120f709d22b154a13f05ec01860f9ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — WebGLRenderingContext: stencilFuncSeparate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: disable() method](Web-API-WebGLRenderingContext-disable--0318c31da4.md) · [WebGLRenderingContext: enable() method](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGLRenderingContext: stencilFunc() method](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md) · [WebGLRenderingContext: stencilOp() method](Web-API-WebGLRenderingContext-stencilOp--21a79f0b84.md) · [WebGLRenderingContext: stencilOpSeparate() method](Web-API-WebGLRenderingContext-stencilOpSeparate--1fcc957737.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilFuncSeparate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/stencilfuncseparate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/stencilfuncseparate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.stencilFuncSeparate`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.stencilFuncSeparate()`** method of
the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) sets the front and/or back
function and reference value for stencil testing.

Stenciling enables and disables drawing on a per-pixel basis. It is typically used in
multipass rendering to achieve special effects.

## Syntax

```js-nolint
stencilFuncSeparate(face, func, ref, mask)
```

### Parameters

- `face`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying whether the front and/or back stencil state is
    updated. The possible values are:
    - `gl.FRONT`
    - `gl.BACK`
    - `gl.FRONT_AND_BACK`

- `func`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the test function. The default function is
    `gl.ALWAYS`. The possible values are:
    - `gl.NEVER`: Never pass.
    - `gl.LESS`: Pass if `(ref & mask) < (stencil & mask)`.
    - `gl.EQUAL`: Pass if `(ref & mask) = (stencil & mask)`.
    - `gl.LEQUAL`: Pass if `(ref & mask) <= (stencil & mask)`.
    - `gl.GREATER`: Pass if `(ref & mask) > (stencil & mask)`.
    - `gl.NOTEQUAL`: Pass if `(ref & mask) !== (stencil & mask)`.
    - `gl.GEQUAL`: Pass if `(ref & mask) >= (stencil & mask)`.
    - `gl.ALWAYS`: Always pass.

- `ref`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the reference value for the stencil test. This
    value is clamped to the range 0 to 2^n - 1 where n is the number of bitplanes
    in the stencil buffer. The default value is 0.
- `mask`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying a bit-wise mask that is used to AND the reference
    value and the stored stencil value when the test is done. The default value is all 1.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The stencil testing is disabled by default. To enable or disable stencil testing, use
the [enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) and
[disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md) methods with the argument
`gl.STENCIL_TEST`.

```js
gl.enable(gl.STENCIL_TEST);
gl.stencilFuncSeparate(gl.FRONT, gl.LESS, 0.2, 1110011);
```

To get the current stencil function, reference value, or other stencil information,
query the following constants with [getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md).

```js
gl.getParameter(gl.STENCIL_FUNC);
gl.getParameter(gl.STENCIL_VALUE_MASK);
gl.getParameter(gl.STENCIL_REF);
gl.getParameter(gl.STENCIL_BACK_FUNC);
gl.getParameter(gl.STENCIL_BACK_VALUE_MASK);
gl.getParameter(gl.STENCIL_BACK_REF);
gl.getParameter(gl.STENCIL_BITS);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilFuncSeparate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilFuncSeparate)

## See also

- [WebGLRenderingContext.stencilFunc()](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md)
- [WebGLRenderingContext.stencilMask()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMask)
- [WebGLRenderingContext.stencilMaskSeparate()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMaskSeparate)
- [WebGLRenderingContext.stencilOp()](Web-API-WebGLRenderingContext-stencilOp--21a79f0b84.md)
- [WebGLRenderingContext.stencilOpSeparate()](Web-API-WebGLRenderingContext-stencilOpSeparate--1fcc957737.md)
