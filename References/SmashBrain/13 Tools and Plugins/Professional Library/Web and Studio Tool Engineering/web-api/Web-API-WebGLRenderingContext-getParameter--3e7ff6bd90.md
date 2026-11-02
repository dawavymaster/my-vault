---
title: 'MDN — WebGLRenderingContext: getParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8aaca5391f6e77062e305e34afbc37a67aca52a28243d4c1b2ec6b2ffe3dfea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2765
---

# MDN — WebGLRenderingContext: getParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_disjoint_timer_query extension](Web-API-EXT_disjoint_timer_query--971b6076a4.md) · [OES_standard_derivatives extension](Web-API-OES_standard_derivatives--44bba3cb7b.md) · [OES_vertex_array_object extension](Web-API-OES_vertex_array_object--366eefd6ef.md) · [OVR_multiview2 extension](Web-API-OVR_multiview2--cadc211239.md) · [WEBGL_compressed_texture_astc extension](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) · [WEBGL_compressed_texture_etc extension](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getParameter`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getParameter()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns a value for the passed
parameter name.

## Syntax

```js-nolint
getParameter(pname)
```

### Parameters

- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying which parameter value to return. See below for
    possible values.

### Return value

Depends on the parameter.

## Parameter names

### WebGL 1

You can query the following `pname` parameters when using a
[WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md).

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Constant</th>
      <th scope="col">Returned type</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>gl.ACTIVE_TEXTURE</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.ALIASED_LINE_WIDTH_RANGE</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 2 elements)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.ALIASED_POINT_SIZE_RANGE</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 2 elements)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.ALPHA_BITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.ARRAY_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_COLOR</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 4 values)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_DST_ALPHA</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_DST_RGB</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_EQUATION</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_EQUATION_ALPHA</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_EQUATION_RGB</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_SRC_ALPHA</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLEND_SRC_RGB</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.BLUE_BITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.COLOR_CLEAR_VALUE</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 4 values)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.COLOR_WRITEMASK</code></td>
      <td>
        <code>sequence&#x3C;[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)></code>
        (with 4 values)
      </td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.COMPRESSED_TEXTURE_FORMATS</code></td>
      <td>[Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md)</td>
      <td>
        Returns the compressed texture formats.<br /><br />When using the
        [WEBGL_compressed_texture_s3tc](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md) extension:
        <ul>
          <li><code>ext.COMPRESSED_RGB_S3TC_DXT1_EXT</code></li>
          <li><code>ext.COMPRESSED_RGBA_S3TC_DXT1_EXT</code></li>
          <li><code>ext.COMPRESSED_RGBA_S3TC_DXT3_EXT</code></li>
          <li><code>ext.COMPRESSED_RGBA_S3TC_DXT5_EXT</code></li>
        </ul>
        <p>
          When using the
          [WEBGL_compressed_texture_s3tc_srgb](Web-API-WEBGL_compressed_texture_s3tc_srgb--49c2ad8f62.md)
          extension:
        </p>
        <ul>
          <li><code>ext.COMPRESSED_SRGB_S3TC_DXT1_EXT</code></li>
          <li><code>ext.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT</code></li>
          <li><code>ext.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT</code></li>
          <li><code>ext.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT</code></li>
        </ul>
        When using the [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md)
        extension:
        <ul>
          <li><code>ext.COMPRESSED_R11_EAC</code></li>
          <li><code>ext.COMPRESSED_SIGNED_R11_EAC</code></li>
          <li><code>ext.COMPRESSED_RG11_EAC</code></li>
          <li><code>ext.COMPRESSED_SIGNED_RG11_EAC</code></li>
          <li><code>ext.COMPRESSED_RGB8_ETC2</code></li>
          <li><code>ext.COMPRESSED_RGBA8_ETC2_EAC</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ETC2</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC</code></li>
          <li><code>ext.COMPRESSED_RGB8_PUNCHTHROUGH_ALPHA1_ETC2</code></li>
          <li><code>ext.COMPRESSED_SRGB8_PUNCHTHROUGH_ALPHA1_ETC2</code></li>
        </ul>
        When using the
        [WEBGL_compressed_texture_pvrtc](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md) extension:
        <ul>
          <li><code>ext.COMPRESSED_RGB_PVRTC_4BPPV1_IMG</code></li>
          <li><code>ext.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG</code></li>
          <li><code>ext.COMPRESSED_RGB_PVRTC_2BPPV1_IMG</code></li>
          <li><code>ext.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG</code></li>
        </ul>
        When using the
        [WEBGL_compressed_texture_etc1](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_etc1) extension:
        <ul>
          <li><code>ext.COMPRESSED_RGB_ETC1_WEBGL</code></li>
        </ul>
        When using the
        [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) extension:
        <ul>
          <li><code>ext.COMPRESSED_RGBA_ASTC_4x4_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_5x4_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_5x5_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_6x5_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_6x6_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_8x5_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_8x6_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_8x8_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_10x5_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_10x6_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_10x6_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_10x10_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_12x10_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR</code></li>
          <li><code>ext.COMPRESSED_RGBA_ASTC_12x12_KHR</code></li>
          <li><code>ext.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR</code></li>
        </ul>
      </td>
    </tr>
    <tr>
      <td><code>gl.CULL_FACE</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.CULL_FACE_MODE</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        <code>gl.FRONT</code>, <code>gl.BACK</code> or
        <code>gl.FRONT_AND_BACK</code>. See also
        [cullFace](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/cullFace)
      </td>
    </tr>
    <tr>
      <td><code>gl.CURRENT_PROGRAM</code></td>
      <td>[WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) or <code>null</code></td>
      <td>
        See
        [useProgram](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/useProgram).
      </td>
    </tr>
    <tr>
      <td><code>gl.DEPTH_BITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.DEPTH_CLEAR_VALUE</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.DEPTH_FUNC</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.DEPTH_RANGE</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 2 elements)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.DEPTH_TEST</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.DEPTH_WRITEMASK</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.DITHER</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.ELEMENT_ARRAY_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.FRAMEBUFFER_BINDING</code></td>
      <td>[WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) or <code>null</code></td>
      <td>
        <code>null</code> corresponds to a binding to the default framebuffer.
        See also
        [bindFramebuffer](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.FRONT_FACE</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        <code>gl.CW</code> or <code>gl.CCW</code>. See also
        [frontFace](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/frontFace).
      </td>
    </tr>
    <tr>
      <td><code>gl.GENERATE_MIPMAP_HINT</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        <code>gl.FASTEST</code>, <code>gl.NICEST</code> or
        <code>gl.DONT_CARE</code>. See also
        [hint](Web-API-WebGLRenderingContext-hint--4bf4f7e7da.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.GREEN_BITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.IMPLEMENTATION_COLOR_READ_FORMAT</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.IMPLEMENTATION_COLOR_READ_TYPE</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.LINE_WIDTH</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_COMBINED_TEXTURE_IMAGE_UNITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_CUBE_MAP_TEXTURE_SIZE</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_FRAGMENT_UNIFORM_VECTORS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_RENDERBUFFER_SIZE</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_TEXTURE_IMAGE_UNITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_TEXTURE_SIZE</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VARYING_VECTORS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VERTEX_ATTRIBS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VERTEX_TEXTURE_IMAGE_UNITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VERTEX_UNIFORM_VECTORS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VIEWPORT_DIMS</code></td>
      <td>[Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) (with 2 elements)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.PACK_ALIGNMENT</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.POLYGON_OFFSET_FACTOR</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.POLYGON_OFFSET_FILL</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.POLYGON_OFFSET_UNITS</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.RED_BITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.RENDERBUFFER_BINDING</code></td>
      <td>[WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer) or <code>null</code></td>
      <td>
        See
        [bindRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindRenderbuffer).
      </td>
    </tr>
    <tr>
      <td><code>gl.RENDERER</code></td>
      <td>string</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SAMPLE_BUFFERS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SAMPLE_COVERAGE_INVERT</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SAMPLE_COVERAGE_VALUE</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SAMPLES</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SCISSOR_BOX</code></td>
      <td>[Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) (with 4 elements)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SCISSOR_TEST</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SHADING_LANGUAGE_VERSION</code></td>
      <td>string</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BACK_FAIL</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BACK_FUNC</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BACK_PASS_DEPTH_FAIL</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BACK_PASS_DEPTH_PASS</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BACK_REF</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BACK_VALUE_MASK</code></td>
      <td>[GLuint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BACK_WRITEMASK</code></td>
      <td>[GLuint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_BITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_CLEAR_VALUE</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_FAIL</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_FUNC</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_PASS_DEPTH_FAIL</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_PASS_DEPTH_PASS</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_REF</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_TEST</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_VALUE_MASK</code></td>
      <td>[GLuint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.STENCIL_WRITEMASK</code></td>
      <td>[GLuint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SUBPIXEL_BITS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.TEXTURE_BINDING_2D</code></td>
      <td>[WebGLTexture](Web-API-WebGLTexture--92701306de.md) or <code>null</code></td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.TEXTURE_BINDING_CUBE_MAP</code></td>
      <td>[WebGLTexture](Web-API-WebGLTexture--92701306de.md) or <code>null</code></td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_ALIGNMENT</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_COLORSPACE_CONVERSION_WEBGL</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_FLIP_Y_WEBGL</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.VENDOR</code></td>
      <td>string</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.VERSION</code></td>
      <td>string</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.VIEWPORT</code></td>
      <td>[Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) (with 4 elements)</td>
      <td></td>
    </tr>
  </tbody>
</table>

### WebGL 2

You can query the following `pname` parameters when using a
[WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md).

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Constant</th>
      <th scope="col">Returned type</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>gl.COPY_READ_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) or <code>null</code></td>
      <td>
        See
        [bindBuffer](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.COPY_WRITE_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) or <code>null</code></td>
      <td>
        See
        [bindBuffer](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md).
      </td>
    </tr>
    <tr>
      <td>
        <code>gl.DRAW_BUFFER<em>i</em></code>
      </td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        <code>gl.BACK</code>, <code>gl.NONE</code> or
        <code>gl.COLOR_ATTACHMENT{0-15}</code>. See also
        [drawBuffers](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawBuffers).
      </td>
    </tr>
    <tr>
      <td><code>gl.DRAW_FRAMEBUFFER_BINDING</code></td>
      <td>[WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) or <code>null</code></td>
      <td>
        <code>null</code> corresponds to a binding to the default framebuffer.
        See also
        [bindFramebuffer](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.FRAGMENT_SHADER_DERIVATIVE_HINT</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        <code>gl.FASTEST</code>, <code>gl.NICEST</code> or
        <code>gl.DONT_CARE</code>. See also
        [hint](Web-API-WebGLRenderingContext-hint--4bf4f7e7da.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.MAX_3D_TEXTURE_SIZE</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_ARRAY_TEXTURE_LAYERS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_CLIENT_WAIT_TIMEOUT_WEBGL</code></td>
      <td>[GLint64](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_COLOR_ATTACHMENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_COMBINED_FRAGMENT_UNIFORM_COMPONENTS</code></td>
      <td>[GLint64](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_COMBINED_UNIFORM_BLOCKS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_COMBINED_VERTEX_UNIFORM_COMPONENTS</code></td>
      <td>[GLint64](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_DRAW_BUFFERS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_ELEMENT_INDEX</code></td>
      <td>[GLint64](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_ELEMENTS_INDICES</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_ELEMENTS_VERTICES</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_FRAGMENT_INPUT_COMPONENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_FRAGMENT_UNIFORM_BLOCKS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_FRAGMENT_UNIFORM_COMPONENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_PROGRAM_TEXEL_OFFSET</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_SAMPLES</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_SERVER_WAIT_TIMEOUT</code></td>
      <td>[GLint64](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_TEXTURE_LOD_BIAS</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_TRANSFORM_FEEDBACK_INTERLEAVED_COMPONENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_TRANSFORM_FEEDBACK_SEPARATE_ATTRIBS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_TRANSFORM_FEEDBACK_SEPARATE_COMPONENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_UNIFORM_BLOCK_SIZE</code></td>
      <td>[GLint64](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_UNIFORM_BUFFER_BINDINGS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VARYING_COMPONENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VERTEX_OUTPUT_COMPONENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VERTEX_UNIFORM_BLOCKS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MAX_VERTEX_UNIFORM_COMPONENTS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.MIN_PROGRAM_TEXEL_OFFSET</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.PACK_ROW_LENGTH</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.PACK_SKIP_PIXELS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.PACK_SKIP_ROWS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.PIXEL_PACK_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) or <code>null</code></td>
      <td>
        See
        [bindBuffer](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.PIXEL_UNPACK_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) or <code>null</code></td>
      <td>
        See
        [bindBuffer](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.RASTERIZER_DISCARD</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.READ_BUFFER</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.READ_FRAMEBUFFER_BINDING</code></td>
      <td>[WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) or <code>null</code></td>
      <td>
        <code>null</code> corresponds to a binding to the default framebuffer.
        See also
        [bindFramebuffer](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.SAMPLE_ALPHA_TO_COVERAGE</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SAMPLE_COVERAGE</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.SAMPLER_BINDING</code></td>
      <td>[WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler) or <code>null</code></td>
      <td>
        See
        [bindSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindSampler).
      </td>
    </tr>
    <tr>
      <td><code>gl.TEXTURE_BINDING_2D_ARRAY</code></td>
      <td>[WebGLTexture](Web-API-WebGLTexture--92701306de.md) or <code>null</code></td>
      <td>
        See
        [bindTexture](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindTexture).
      </td>
    </tr>
    <tr>
      <td><code>gl.TEXTURE_BINDING_3D</code></td>
      <td>[WebGLTexture](Web-API-WebGLTexture--92701306de.md) or <code>null</code></td>
      <td>
        See
        [bindTexture](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindTexture).
      </td>
    </tr>
    <tr>
      <td><code>gl.TRANSFORM_FEEDBACK_ACTIVE</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.TRANSFORM_FEEDBACK_BINDING</code></td>
      <td>
        [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback) or <code>null</code>
      </td>
      <td>
        See
        [bindTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindTransformFeedback).
      </td>
    </tr>
    <tr>
      <td><code>gl.TRANSFORM_FEEDBACK_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) or <code>null</code></td>
      <td>
        See
        [bindBuffer](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.TRANSFORM_FEEDBACK_PAUSED</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td></td>
    </tr>
    <tr>
      <td><code>gl.UNIFORM_BUFFER_BINDING</code></td>
      <td>[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) or <code>null</code></td>
      <td>
        See
        [bindBuffer](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.UNIFORM_BUFFER_OFFSET_ALIGNMENT</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_IMAGE_HEIGHT</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_ROW_LENGTH</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_SKIP_IMAGES</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_SKIP_PIXELS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_SKIP_ROWS</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>
        See
        [pixelStorei](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md).
      </td>
    </tr>
    <tr>
      <td><code>gl.VERTEX_ARRAY_BINDING</code></td>
      <td>
        [WebGLVertexArrayObject](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject) or <code>null</code>
      </td>
      <td>
        See
        [bindVertexArray](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindVertexArray).
      </td>
    </tr>
  </tbody>
</table>

### WebGL extensions

You can query the following `pname` parameters when using [WebGL extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md):

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Constant</th>
      <th scope="col">Returned type</th>
      <th scope="col">Extension</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>ext.MAX_TEXTURE_MAX_ANISOTROPY_EXT</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>[EXT_texture_filter_anisotropic](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_filter_anisotropic)</td>
      <td>Maximum available anisotropy.</td>
    </tr>
    <tr>
      <td><code>ext.FRAGMENT_SHADER_DERIVATIVE_HINT_OES</code></td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>[OES_standard_derivatives](Web-API-OES_standard_derivatives--44bba3cb7b.md)</td>
      <td>
        Accuracy of the derivative calculation for the GLSL built-in functions:
        <code>dFdx</code>, <code>dFdy</code>, and <code>fwidth</code>.
      </td>
    </tr>
    <tr>
      <td><code>ext.MAX_COLOR_ATTACHMENTS_WEBGL</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>[WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)</td>
      <td>The maximum number of framebuffer color attachment points.</td>
    </tr>
    <tr>
      <td><code>ext.MAX_DRAW_BUFFERS_WEBGL</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>[WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)</td>
      <td>The maximum number of draw buffers.</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.DRAW_BUFFER0_WEBGL<br />ext.DRAW_BUFFER1_WEBGL<br />ext.DRAW_BUFFER2_WEBGL<br />ext.DRAW_BUFFER3_WEBGL<br />ext.DRAW_BUFFER4_WEBGL<br />ext.DRAW_BUFFER5_WEBGL<br />ext.DRAW_BUFFER6_WEBGL<br />ext.DRAW_BUFFER7_WEBGL<br />ext.DRAW_BUFFER8_WEBGL<br />ext.DRAW_BUFFER9_WEBGL<br />ext.DRAW_BUFFER10_WEBGL<br />ext.DRAW_BUFFER11_WEBGL<br />ext.DRAW_BUFFER12_WEBGL<br />ext.DRAW_BUFFER13_WEBGL<br />ext.DRAW_BUFFER14_WEBGL<br />ext.DRAW_BUFFER15_WEBGL</code
        >
      </td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>[WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)</td>
      <td>Drawing buffers.</td>
    </tr>
    <tr>
      <td><code>ext.VERTEX_ARRAY_BINDING_OES</code></td>
      <td>
        [WebGLVertexArrayObjectOES](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject)
      </td>
      <td>[OES_vertex_array_object](Web-API-OES_vertex_array_object--366eefd6ef.md)</td>
      <td>Bound vertex array object (VAO).</td>
    </tr>
    <tr>
      <td><code>ext.TIMESTAMP_EXT</code></td>
      <td>[GLuint64EXT](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td><p>[EXT_disjoint_timer_query](Web-API-EXT_disjoint_timer_query--971b6076a4.md)</p></td>
      <td>The current time.</td>
    </tr>
    <tr>
      <td><code>ext.GPU_DISJOINT_EXT</code></td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>[EXT_disjoint_timer_query](Web-API-EXT_disjoint_timer_query--971b6076a4.md)</td>
      <td>
        <p>Returns whether or not the GPU performed any disjoint operation.</p>
      </td>
    </tr>
    <tr>
      <td><code>ext.MAX_VIEWS_OVR</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>[OVR_multiview2](Web-API-OVR_multiview2--cadc211239.md)</td>
      <td>Maximum number of views.</td>
    </tr>
  </tbody>
</table>

## Examples

```js
gl.getParameter(gl.DITHER);
gl.getParameter(gl.VERSION);
gl.getParameter(gl.VIEWPORT);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getParameter)

## See also

- [WebGLRenderingContext.enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md)
- [WebGLRenderingContext.disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md)
- [EXT_texture_filter_anisotropic](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_filter_anisotropic)
- [OES_standard_derivatives](Web-API-OES_standard_derivatives--44bba3cb7b.md)
- [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)
- [EXT_disjoint_timer_query](Web-API-EXT_disjoint_timer_query--971b6076a4.md)
