---
title: MDN — Using WebGL extensions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Using_Extensions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd3f469175c3075687f581972ada936bc3e5d8962bb56a6900dec3c4437b2824
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 398
---

# MDN — Using WebGL extensions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) · [EXT_color_buffer_half_float extension](Web-API-EXT_color_buffer_half_float--1ee0075a4a.md) · [EXT_disjoint_timer_query extension](Web-API-EXT_disjoint_timer_query--971b6076a4.md) · [EXT_float_blend extension](Web-API-EXT_float_blend--82b4333246.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md) · [EXT_texture_compression_bptc extension](Web-API-EXT_texture_compression_bptc--f493d191f2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Using_Extensions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/using_extensions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/using_extensions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Using_Extensions)

WebGL, like its sister APIs (OpenGL and OpenGL ES), supports extensions. A complete list of extensions is available in the [khronos webgl extension registry](https://registry.khronos.org/webgl/extensions/).

> [!NOTE]
> In WebGL, unlike in other GL APIs, extensions are only available if explicitly requested.

## Canonical extension names, vendor prefixes and preferences

Extensions may be supported by browser vendors before being officially ratified (but only when they are in draft stage). In that case, their name can be prefixed by the vendor prefix (`MOZ_`, `WEBKIT_`, etc.) or the extension is only available once a browser preference has been toggled.

If you wish to work with the bleeding edge of extensions, and want to keep working on upon ratification (assuming, of course, that the extension doesn't change in incompatible ways), that you query the canonical extension name as well as the vendor extension name. For instance:

```js
const ext =
  gl.getExtension("OES_vertex_array_object") ||
  gl.getExtension("MOZ_OES_vertex_array_object") ||
  gl.getExtension("WEBKIT_OES_vertex_array_object");
```

Note that, vendor prefix have been discouraged thus most browser implement experimental extensions behind a feature flag rather than vendor prefix.

The feature flags are:

- `webgl.enable-draft-extensions` in Firefox
- `chrome://flags/#enable-webgl-draft-extensions` in Chromium based browsers (Chrome, Opera).

## Naming conventions

WebGL extensions are prefixed with "ANGLE", "OES", "EXT" or "WEBGL". These prefixes reflect origin and intent:

- `ANGLE_`: Extensions that are written by the [ANGLE library](https://en.wikipedia.org/wiki/ANGLE_%28software%29) authors.
- `OES_` and `KHR_`: Extensions that mirror functionality from OpenGL ES (OES) or OpenGL API extensions approved by the respective architecture review boards (Khronos).
- `OVR_`: Extensions that optimize for virtual reality.
- `EXT_`: Extensions that mirror other OpenGL ES or OpenGL API extensions.
- `WEBGL_`: Extensions that are WebGL-specific and intended to be compatible with multiple web browsers. It should also be used for extensions which originated with the OpenGL ES or OpenGL APIs, but whose behavior has been significantly altered.

## Querying available extensions

The WebGL context supports querying what extensions are available.

```js
const availableExtensions = gl.getSupportedExtensions();
```

The [WebGLRenderingContext.getSupportedExtensions()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getSupportedExtensions) method returns an array of strings, one for each supported extension.

## Extension list

The current extensions are:

- [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md)
- [EXT_blend_minmax](https://developer.mozilla.org/en-US/docs/Web/API/EXT_blend_minmax)
- [EXT_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_float)
- [EXT_color_buffer_half_float](Web-API-EXT_color_buffer_half_float--1ee0075a4a.md)
- [EXT_disjoint_timer_query](Web-API-EXT_disjoint_timer_query--971b6076a4.md)
- [EXT_float_blend](Web-API-EXT_float_blend--82b4333246.md)
- [EXT_frag_depth](https://developer.mozilla.org/en-US/docs/Web/API/EXT_frag_depth)
- [EXT_shader_texture_lod](https://developer.mozilla.org/en-US/docs/Web/API/EXT_shader_texture_lod)
- [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md)
- [EXT_texture_compression_bptc](Web-API-EXT_texture_compression_bptc--f493d191f2.md)
- [EXT_texture_compression_rgtc](Web-API-EXT_texture_compression_rgtc--a594aff742.md)
- [EXT_texture_filter_anisotropic](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_filter_anisotropic)
- [EXT_texture_norm16](Web-API-EXT_texture_norm16--81083ea721.md)
- [KHR_parallel_shader_compile](https://developer.mozilla.org/en-US/docs/Web/API/KHR_parallel_shader_compile)
- [OES_draw_buffers_indexed](Web-API-OES_draw_buffers_indexed--811ee7ab21.md)
- [OES_element_index_uint](https://developer.mozilla.org/en-US/docs/Web/API/OES_element_index_uint)
- [OES_fbo_render_mipmap](https://developer.mozilla.org/en-US/docs/Web/API/OES_fbo_render_mipmap)
- [OES_standard_derivatives](Web-API-OES_standard_derivatives--44bba3cb7b.md)
- [OES_texture_float](Web-API-OES_texture_float--e7f0849fe7.md)
- [OES_texture_float_linear](https://developer.mozilla.org/en-US/docs/Web/API/OES_texture_float_linear)
- [OES_texture_half_float](Web-API-OES_texture_half_float--b5cf946a44.md)
- [OES_texture_half_float_linear](https://developer.mozilla.org/en-US/docs/Web/API/OES_texture_half_float_linear)
- [OES_vertex_array_object](Web-API-OES_vertex_array_object--366eefd6ef.md)
- [OVR_multiview2](Web-API-OVR_multiview2--cadc211239.md)
- [WEBGL_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_color_buffer_float)
- [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md)
- [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md)
- [WEBGL_compressed_texture_etc1](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_etc1)
- [WEBGL_compressed_texture_pvrtc](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md)
- [WEBGL_compressed_texture_s3tc](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md)
- [WEBGL_compressed_texture_s3tc_srgb](Web-API-WEBGL_compressed_texture_s3tc_srgb--49c2ad8f62.md)
- [WEBGL_debug_renderer_info](Web-API-WEBGL_debug_renderer_info--bcc9db1972.md)
- [WEBGL_debug_shaders](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_debug_shaders)
- [WEBGL_depth_texture](Web-API-WEBGL_depth_texture--046c3f3611.md)
- [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)
- [WEBGL_lose_context](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_lose_context)
- [WEBGL_multi_draw](Web-API-WEBGL_multi_draw--4302fb80f3.md)

## Enabling an extension

Before an extension can be used it has to be enabled using [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension). For example:

```js
const ext = gl.getExtension("OES_texture_float");
```

The return value is `null` if the extension is not supported, or an extension object otherwise.

## Extension objects

If an extension defines specific symbols or functions that are not available in the core specification of WebGL, they will be available on the extension object returned by the call to `gl.getExtension()`.

## See also

- [WebGLRenderingContext.getSupportedExtensions()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getSupportedExtensions)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [webglreport.com](https://webglreport.com/)
- [web3dsurvey.com - WebGL Extension Support Survey](https://web3dsurvey.com/)
