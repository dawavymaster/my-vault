---
title: 'MDN — WebGLRenderingContext: checkFramebufferStatus() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/checkFramebufferStatus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4a5551bb8a8d02dcedfe540864d111da98d7c6e6b4007fec675c39e7b5eda79a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
---

# MDN — WebGLRenderingContext: checkFramebufferStatus() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OVR_multiview2 extension](Web-API-OVR_multiview2--cadc211239.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/checkFramebufferStatus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/checkframebufferstatus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/checkframebufferstatus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.checkFramebufferStatus`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.checkFramebufferStatus()`** method
of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns the completeness
status of the [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) object.

## Syntax

```js-nolint
checkFramebufferStatus(target)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target). Possible values:
    - `gl.FRAMEBUFFER`
      - : Collection buffer data storage of color, alpha,
        depth and stencil buffers used to render an image.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.DRAW_FRAMEBUFFER`
      - : Equivalent to `gl.FRAMEBUFFER`.
        Used as a destination for drawing, rendering, clearing, and writing operations.
    - `gl.READ_FRAMEBUFFER`
      - : Used as a source for reading operations.

### Return value

A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the completeness status of the framebuffer or
`0` if an error occurs. Possible enum return values:

- `gl.FRAMEBUFFER_COMPLETE`: The framebuffer is ready to display.
- `gl.FRAMEBUFFER_INCOMPLETE_ATTACHMENT`: The attachment types are
  mismatched or not all framebuffer attachment points are framebuffer attachment
  complete.
- `gl.FRAMEBUFFER_INCOMPLETE_MISSING_ATTACHMENT`: There is no attachment.
- `gl.FRAMEBUFFER_INCOMPLETE_DIMENSIONS`: Height and width of the
  attachment are not the same.
- `gl.FRAMEBUFFER_UNSUPPORTED`: The format of the attachment is not
  supported or if depth and stencil attachments are not the same renderbuffer.
- When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md), the
  following values can be returned additionally:
  - `gl.FRAMEBUFFER_INCOMPLETE_MULTISAMPLE`: The values of
    `gl.RENDERBUFFER_SAMPLES` are different among attached renderbuffers,
    or are non-zero if the attached images are a mix of renderbuffers and textures.

- When using the [OVR_multiview2](Web-API-OVR_multiview2--cadc211239.md) extension, the following value can be
  returned additionally:
  - `ext.FRAMEBUFFER_INCOMPLETE_VIEW_TARGETS_OVR`: If
    `baseViewIndex` is not the same for all framebuffer attachment points
    where the value of `FRAMEBUFFER_ATTACHMENT_OBJECT_TYPE` is not
    `NONE`, the framebuffer is considered incomplete.

## Examples

```js
const canvas = document.getElementById("canvas");
const gl = canvas.getContext("webgl");
const framebuffer = gl.createFramebuffer();

// …

gl.checkFramebufferStatus(gl.FRAMEBUFFER);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/checkFramebufferStatus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/checkFramebufferStatus)

## See also

- [WebGLRenderingContext.createFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createFramebuffer)
- [WebGLRenderingContext.deleteFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteFramebuffer)
- [WebGLRenderingContext.isFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isFramebuffer)
- Other buffers: [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer), [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
