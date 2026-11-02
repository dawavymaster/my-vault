---
title: 'MDN — WebGLRenderingContext: getRenderbufferParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getRenderbufferParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb2aff5682b2be2bae5419ff1c4aa5f533ce08468e86976c1875287e5ef89543
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
---

# MDN — WebGLRenderingContext: getRenderbufferParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: renderbufferStorage() method](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getRenderbufferParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getrenderbufferparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getrenderbufferparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getRenderbufferParameter`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getRenderbufferParameter()`**
method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns information
about the renderbuffer.

## Syntax

```js-nolint
getRenderbufferParameter(target, pname)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the target renderbuffer object. Possible values:
    - `gl.RENDERBUFFER`
      - : Buffer data storage for single images in a
        renderable internal format.

- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the information to query. Possible values:
    - `gl.RENDERBUFFER_WIDTH`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating
        the width of the image of the currently bound renderbuffer.
    - `gl.RENDERBUFFER_HEIGHT`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating
        the height of the image of the currently bound renderbuffer.
    - `gl.RENDERBUFFER_INTERNAL_FORMAT`
      - : Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the internal format of the currently bound renderbuffer. The default is
        `gl.RGBA4`. Possible return values:
        - `gl.RGBA4`: 4 red bits, 4 green bits, 4 blue bits 4 alpha bits.
        - `gl.RGB565`: 5 red bits, 6 green bits, 5 blue bits.
        - `gl.RGB5_A1`: 5 red bits, 5 green bits, 5 blue bits, 1 alpha bit.
        - `gl.DEPTH_COMPONENT16`: 16 depth bits.
        - `gl.STENCIL_INDEX8`: 8 stencil bits.

    - `gl.RENDERBUFFER_GREEN_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) that is
        the resolution size (in bits) for the green color.
    - `gl.RENDERBUFFER_BLUE_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) that is
        the resolution size (in bits) for the blue color.
    - `gl.RENDERBUFFER_RED_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) that is
        the resolution size (in bits) for the red color.
    - `gl.RENDERBUFFER_ALPHA_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) that is
        the resolution size (in bits) for the alpha component.
    - `gl.RENDERBUFFER_DEPTH_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) that is
        the resolution size (in bits) for the depth component.
    - `gl.RENDERBUFFER_STENCIL_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) that
        is the resolution size (in bits) for the stencil component.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following value is available additionally:
    - `gl.RENDERBUFFER_SAMPLES`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the number of samples of the image of the currently bound
        renderbuffer.

### Return value

Depends on the requested information (as specified with `pname`). Either a
[GLint](Web-API-WebGL_API-Types--fcae344f99.md) or a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md).

## Examples

```js
gl.getRenderbufferParameter(gl.RENDERBUFFER, gl.RENDERBUFFER_WIDTH);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getRenderbufferParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getRenderbufferParameter)

## See also

- [WebGLRenderingContext.bindRenderbuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindRenderbuffer)
- [WebGLRenderingContext.createRenderbuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createRenderbuffer)
- [WebGLRenderingContext.deleteRenderbuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteRenderbuffer)
- [WebGLRenderingContext.renderbufferStorage()](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md)
- Other buffers: [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer), [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer)
