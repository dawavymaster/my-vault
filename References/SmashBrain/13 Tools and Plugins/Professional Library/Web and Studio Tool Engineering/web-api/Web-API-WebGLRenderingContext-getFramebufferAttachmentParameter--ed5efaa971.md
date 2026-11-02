---
title: 'MDN — WebGLRenderingContext: getFramebufferAttachmentParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getFramebufferAttachmentParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0574952c0e73d377256b682433e0d65669dae89faa3e41124af60bdbff920594
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 892
---

# MDN — WebGLRenderingContext: getFramebufferAttachmentParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md) · [OVR_multiview2 extension](Web-API-OVR_multiview2--cadc211239.md) · [WEBGL_draw_buffers extension](Web-API-WEBGL_draw_buffers--a848201dc6.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLTexture](Web-API-WebGLTexture--92701306de.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getFramebufferAttachmentParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getframebufferattachmentparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getframebufferattachmentparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getFramebufferAttachmentParameter`

## Reference text

*[worker availability: see upstream page]*

The
**`WebGLRenderingContext.getFramebufferAttachmentParameter()`**
method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns information
about a framebuffer's attachment.

## Syntax

```js-nolint
getFramebufferAttachmentParameter(target, attachment, pname)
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

- `attachment`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the attachment point for the
    `texture`. Possible values:
    - `gl.COLOR_ATTACHMENT0`: Texture attachment for the framebuffer's
      color buffer.
    - `gl.DEPTH_ATTACHMENT`: Texture attachment for the framebuffer's depth
      buffer.
    - `gl.STENCIL_ATTACHMENT`: Texture attachment for the framebuffer's
      stencil buffer.
    - `gl.DEPTH_STENCIL_ATTACHMENT`: Texture attachment for both, the depth
      and stencil buffer.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.COLOR_ATTACHMENT1 gl.COLOR_ATTACHMENT2 gl.COLOR_ATTACHMENT3 gl.COLOR_ATTACHMENT4 gl.COLOR_ATTACHMENT5 gl.COLOR_ATTACHMENT6 gl.COLOR_ATTACHMENT7 gl.COLOR_ATTACHMENT8 gl.COLOR_ATTACHMENT9 gl.COLOR_ATTACHMENT10 gl.COLOR_ATTACHMENT11 gl.COLOR_ATTACHMENT12 gl.COLOR_ATTACHMENT13 gl.COLOR_ATTACHMENT14 gl.COLOR_ATTACHMENT15`

    When using the [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md) extension:
    - `ext.COLOR_ATTACHMENT0_WEBGL` (same as
      `gl.COLOR_ATTACHMENT0`)
      `ext.COLOR_ATTACHMENT1_WEBGL ext.COLOR_ATTACHMENT2_WEBGL ext.COLOR_ATTACHMENT3_WEBGL ext.COLOR_ATTACHMENT4_WEBGL ext.COLOR_ATTACHMENT5_WEBGL ext.COLOR_ATTACHMENT6_WEBGL ext.COLOR_ATTACHMENT7_WEBGL ext.COLOR_ATTACHMENT8_WEBGL ext.COLOR_ATTACHMENT9_WEBGL ext.COLOR_ATTACHMENT10_WEBGL ext.COLOR_ATTACHMENT11_WEBGL ext.COLOR_ATTACHMENT12_WEBGL ext.COLOR_ATTACHMENT13_WEBGL ext.COLOR_ATTACHMENT14_WEBGL ext.COLOR_ATTACHMENT15_WEBGL`

- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying information to query. Possible values:
    - `gl.FRAMEBUFFER_ATTACHMENT_OBJECT_TYPE`: The type which contains the
      attached image.
    - `gl.FRAMEBUFFER_ATTACHMENT_OBJECT_NAME`: The texture or renderbuffer
      of the attached image ([WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer) or
      [WebGLTexture](Web-API-WebGLTexture--92701306de.md)).
    - `gl.FRAMEBUFFER_ATTACHMENT_TEXTURE_LEVEL`: Mipmap level. Default
      value: 0.
    - `gl.FRAMEBUFFER_ATTACHMENT_TEXTURE_CUBE_MAP_FACE`: The name of
      cube-map face of the texture.

    When using the [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md) extension:
    - `ext.FRAMEBUFFER_ATTACHMENT_COLOR_ENCODING_EXT`: The framebuffer
      color encoding.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.FRAMEBUFFER_ATTACHMENT_ALPHA_SIZE`
    - `gl.FRAMEBUFFER_ATTACHMENT_BLUE_SIZE`
    - `gl.FRAMEBUFFER_ATTACHMENT_COLOR_ENCODING`
    - `gl.FRAMEBUFFER_ATTACHMENT_COMPONENT_TYPE`
    - `gl.FRAMEBUFFER_ATTACHMENT_DEPTH_SIZE`
    - `gl.FRAMEBUFFER_ATTACHMENT_GREEN_SIZE`
    - `gl.FRAMEBUFFER_ATTACHMENT_RED_SIZE`
    - `gl.FRAMEBUFFER_ATTACHMENT_STENCIL_SIZE`
    - `gl.FRAMEBUFFER_ATTACHMENT_TEXTURE_LAYER`

    When using the [OVR_multiview2](Web-API-OVR_multiview2--cadc211239.md) extension:
    - `ext.FRAMEBUFFER_ATTACHMENT_TEXTURE_NUM_VIEWS_OVR`: the number of views of the framebuffer object attachment.
    - `ext.FRAMEBUFFER_ATTACHMENT_TEXTURE_BASE_VIEW_INDEX_OVR`: the base view index of the framebuffer object attachment.

### Return value

Depends on the requested information (as specified with `pname`). Either a
[GLint](Web-API-WebGL_API-Types--fcae344f99.md), a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md), a [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer), or a
[WebGLTexture](Web-API-WebGLTexture--92701306de.md).

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col"><code>pname</code> parameter</th>
      <th scope="col">Return value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_OBJECT_TYPE</code></td>
      <td>
        A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        type of the texture. Either <code>gl.RENDERBUFFER</code>,
        <code>gl.TEXTURE</code>, or if no image is attached,
        <code>gl.NONE</code>.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_OBJECT_NAME</code></td>
      <td>
        The texture ([WebGLTexture](Web-API-WebGLTexture--92701306de.md)) or renderbuffer
        ([WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)) of the attached image.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_TEXTURE_LEVEL</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        mipmap level. Default value: 0.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_TEXTURE_CUBE_MAP_FACE</code></td>
      <td>
        A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        name of cube-map face of the texture. Possible values:
        <ul>
          <li>
            <code>gl.TEXTURE_CUBE_MAP_POSITIVE_X</code>: Image for the positive
            X face of the cube.
          </li>
          <li>
            <code>gl.TEXTURE_CUBE_MAP_NEGATIVE_X</code>: Image for the negative
            X face of the cube.
          </li>
          <li>
            <code>gl.TEXTURE_CUBE_MAP_POSITIVE_Y</code>: Image for the positive
            Y face of the cube.
          </li>
          <li>
            <code>gl.TEXTURE_CUBE_MAP_NEGATIVE_Y</code>: Image for the negative
            Y face of the cube.
          </li>
          <li>
            <code>gl.TEXTURE_CUBE_MAP_POSITIVE_Z</code>: Image for the positive
            Z face of the cube.
          </li>
          <li>
            <code>gl.TEXTURE_CUBE_MAP_NEGATIVE_Z</code>: Image for the negative
            Z face of the cube.
          </li>
        </ul>
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_ALPHA_SIZE</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of bits in the alpha component of the attachment.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_BLUE_SIZE</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of bits in the blue component of the attachment.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_COLOR_ENCODING</code></td>
      <td>
        A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        encoding of components of the specified attachment. Either
        <code>gl.LINEAR</code> or <code>gl.SRGB</code>.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_COMPONENT_TYPE</code></td>
      <td>
        A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        format of the components of the specified attachment. Either
        <code>gl.FLOAT</code>, <code>gl.INT</code>,
        <code>gl.UNSIGNED_INT</code>, <code>gl.SIGNED_NORMALIZED</code>, or
        <code>gl.UNSIGNED_NORMALIZED</code>.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_DEPTH_SIZE</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of bits in the depth component of the attachment.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_GREEN_SIZE</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of bits in the green component of the attachment.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_RED_SIZE</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of bits in the red component of the attachment.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_STENCIL_SIZE</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of bits in the stencil component of the attachment.
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_ATTACHMENT_TEXTURE_LAYER</code></td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of the texture layer which contains the attached image.
      </td>
    </tr>
    <tr>
      <td><code>ext.FRAMEBUFFER_ATTACHMENT_COLOR_ENCODING_EXT</code></td>
      <td>
        A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        framebuffer color encoding. Either <code>gl.LINEAR</code> or
        <code>ext.SRGB_EXT</code>.
      </td>
    </tr>
    <tr>
      <td><code>ext.FRAMEBUFFER_ATTACHMENT_TEXTURE_NUM_VIEWS_OVR</code></td>
      <td>
        A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) indicating
        the number of views of the framebuffer object attachment.
      </td>
    </tr>
    <tr>
      <td>
        <code>ext.FRAMEBUFFER_ATTACHMENT_TEXTURE_BASE_VIEW_INDEX_OVR</code>
      </td>
      <td>
        A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        base view index of the framebuffer object attachment.
      </td>
    </tr>
  </tbody>
</table>

### Exceptions

- A `gl.INVALID_ENUM` error is thrown if `target` is not
  `gl.FRAMEBUFFER`, `gl.DRAW_FRAMEBUFFER`,
  `gl.READ_FRAMEBUFFER` or if `attachment` is not one of the
  accepted attachment points.

## Examples

```js
gl.getFramebufferAttachmentParameter(
  gl.FRAMEBUFFER,
  gl.COLOR_ATTACHMENT0,
  gl.FRAMEBUFFER_ATTACHMENT_OBJECT_TYPE,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getFramebufferAttachmentParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getFramebufferAttachmentParameter)

## See also

- [WebGLRenderingContext.createFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createFramebuffer)
- [WebGLRenderingContext.deleteFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteFramebuffer)
- [WebGLRenderingContext.isFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isFramebuffer)
- Other buffers: [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer), [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
- [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md)
- [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)
