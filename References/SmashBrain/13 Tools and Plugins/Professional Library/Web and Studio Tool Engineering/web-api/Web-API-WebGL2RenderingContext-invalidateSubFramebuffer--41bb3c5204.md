---
title: 'MDN — WebGL2RenderingContext: invalidateSubFramebuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/invalidateSubFramebuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4cc6a57bcc3e25d8ee3cc36971d6143b82dc97e9bad17a4786a0358e0fe48ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — WebGL2RenderingContext: invalidateSubFramebuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/invalidateSubFramebuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/invalidatesubframebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/invalidatesubframebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.invalidateSubFramebuffer`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.invalidateSubFramebuffer()`**
method of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) invalidates
portions of the contents of attachments in a framebuffer.

## Syntax

```js-nolint
invalidateSubFramebuffer(target, attachments, x, y, width, height)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target). Possible values:
    - `gl.FRAMEBUFFER`
      - : Collection buffer data storage of color, alpha,
        depth and stencil buffers used to render an image.
    - `gl.DRAW_FRAMEBUFFER`
      - : Equivalent to `gl.FRAMEBUFFER`.
    - `gl.READ_FRAMEBUFFER`
      - : Used as a source for reading operations.

- `attachments`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the attachment points to
    invalidate. Possible values:
    - `gl.COLOR_ATTACHMENT{0-15}`
      - : Invalidates one of the framebuffer's
        color buffers.
    - `gl.DEPTH_ATTACHMENT`
      - : Invalidates the framebuffer's depth buffer.
    - `gl.STENCIL_ATTACHMENT`
      - : Invalidates the framebuffer's stencil
        buffer.
    - `gl.DEPTH_STENCIL_ATTACHMENT`
      - : Invalidates both the framebuffer's
        depth and stencil buffer.

- `x`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the left origin of the pixel rectangle to
    invalidate.
- `y`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the bottom origin of the pixel rectangle to
    invalidate.
- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the pixel rectangle to invalidate.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the pixel rectangle to invalidate.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.invalidateSubFramebuffer(
  gl.READ_FRAMEBUFFER,
  [gl.COLOR_ATTACHMENT0, gl.COLOR_ATTACHMENT1],
  0,
  0,
  256,
  256,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/invalidateSubFramebuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/invalidateSubFramebuffer)

## See also

- [WebGL2RenderingContext.invalidateFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/invalidateFramebuffer)
