---
title: 'MDN — WebGLRenderingContext: isEnabled() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isEnabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82502750eac130d3e05018d3c8058886177793544bda351f8c67d24bc8d54ba1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — WebGLRenderingContext: isEnabled() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: blendFunc() method](Web-API-WebGLRenderingContext-blendFunc--a4c9ed55c4.md) · [WebGLRenderingContext: depthFunc() method](Web-API-WebGLRenderingContext-depthFunc--ab88ad6ef1.md) · [WebGLRenderingContext: disable() method](Web-API-WebGLRenderingContext-disable--0318c31da4.md) · [WebGLRenderingContext: enable() method](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) · [WebGLRenderingContext: scissor() method](Web-API-WebGLRenderingContext-scissor--ddb6412538.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isEnabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/isenabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/isenabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.isEnabled`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.isEnabled()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) tests whether a specific WebGL
capability is enabled or not for this context.

By default, all capabilities except `gl.DITHER` are
**disabled**.

## Syntax

```js-nolint
isEnabled(cap)
```

### Parameters

- `cap`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying which WebGL capability to test. Possible values:

    | Constant                      | Description                                                                                                                         |
    | ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
    | `gl.BLEND`                    | Blending of the computed fragment color values. See [WebGLRenderingContext.blendFunc()](Web-API-WebGLRenderingContext-blendFunc--a4c9ed55c4.md).                               |
    | `gl.CULL_FACE`                | Culling of polygons. See [WebGLRenderingContext.cullFace()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/cullFace).                                                           |
    | `gl.DEPTH_TEST`               | Depth comparisons and updates to the depth buffer. See [WebGLRenderingContext.depthFunc()](Web-API-WebGLRenderingContext-depthFunc--ab88ad6ef1.md).                            |
    | `gl.DITHER`                   | Dithering of color components before they get written to the color buffer.                                                          |
    | `gl.POLYGON_OFFSET_FILL`      | Adding an offset to depth values of polygon's fragments. See [WebGLRenderingContext.polygonOffset()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/polygonOffset).                  |
    | `gl.SAMPLE_ALPHA_TO_COVERAGE` | Computation of a temporary coverage value determined by the alpha value.                                                            |
    | `gl.SAMPLE_COVERAGE`          | ANDing the fragment's coverage with the temporary coverage value. See [WebGLRenderingContext.sampleCoverage()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/sampleCoverage).        |
    | `gl.SCISSOR_TEST`             | Scissor test that discards fragments that are outside of the scissor rectangle. See [WebGLRenderingContext.scissor()](Web-API-WebGLRenderingContext-scissor--ddb6412538.md). |
    | `gl.STENCIL_TEST`             | Stencil testing and updates to the stencil buffer. See [WebGLRenderingContext.stencilFunc()](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md).                          |

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md), the
    following values are available additionally:

    | Constant                | Description                                                                                                                                              |
    | ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
    | `gl.RASTERIZER_DISCARD` | Primitives are discarded immediately before the rasterization stage, but after the optional transform feedback stage. `gl.clear()` commands are ignored. |

### Return value

A [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating if the capability _cap_ is enabled
(`true`), or not (`false`).

## Examples

```js
gl.isEnabled(gl.STENCIL_TEST);
// false
```

To activate or deactivate a specific capability, use the
[WebGLRenderingContext.enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) and
[WebGLRenderingContext.disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md) methods:

```js
gl.enable(gl.STENCIL_TEST);
gl.disable(gl.STENCIL_TEST);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isEnabled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isEnabled)

## See also

- [WebGLRenderingContext.enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md)
- [WebGLRenderingContext.disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md)
