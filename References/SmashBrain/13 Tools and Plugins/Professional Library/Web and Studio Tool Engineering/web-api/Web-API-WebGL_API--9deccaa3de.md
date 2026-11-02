---
title: 'MDN — WebGL: 2D and 3D graphics for the web'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b356a612ff6c208ac8831943b7e6b860793530e8cd0ef33ac8a58f40d334cc5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1014
---

# MDN — WebGL: 2D and 3D graphics for the web

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [EXT_color_buffer_half_float extension](Web-API-EXT_color_buffer_half_float--1ee0075a4a.md) · [EXT_disjoint_timer_query extension](Web-API-EXT_disjoint_timer_query--971b6076a4.md) · [EXT_float_blend extension](Web-API-EXT_float_blend--82b4333246.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.WebGLRenderingContext', 'api.WebGL2RenderingContext']`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API)*[worker availability: see upstream page]*

**WebGL** (Web Graphics Library) is a JavaScript API for rendering high-performance interactive 3D and 2D graphics within any compatible web browser without the use of plug-ins. WebGL does so by introducing an API that closely conforms to OpenGL ES 2.0 that can be used in HTML [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) elements. This conformance makes it possible for the API to take advantage of hardware graphics acceleration provided by the user's device.

Support for WebGL is present in all modern browsers (see the [compatibility tables](#browser_compatibility) below); however, the user's device must also have hardware that supports these features.

The [WebGL 2](#webgl_2) API introduces support for much of the OpenGL ES 3.0 feature set; it's provided through the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) interface.

The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element is also used by the [Canvas API](Web-API-Canvas_API--69725bfffc.md) to do 2D graphics on web pages.

## Reference

### Standard interfaces

- [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md)
- [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md)
- [WebGLActiveInfo](https://developer.mozilla.org/en-US/docs/Web/API/WebGLActiveInfo)
- [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer)
- [WebGLContextEvent](https://developer.mozilla.org/en-US/docs/Web/API/WebGLContextEvent)
- [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer)
- [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md)
- [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery)
- [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
- [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler)
- [WebGLShader](https://developer.mozilla.org/en-US/docs/Web/API/WebGLShader)
- [WebGLShaderPrecisionFormat](https://developer.mozilla.org/en-US/docs/Web/API/WebGLShaderPrecisionFormat)
- [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync)
- [WebGLTexture](Web-API-WebGLTexture--92701306de.md)
- [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback)
- [WebGLUniformLocation](https://developer.mozilla.org/en-US/docs/Web/API/WebGLUniformLocation)
- [WebGLVertexArrayObject](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject)

### Extensions

- [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md)
- [EXT_blend_minmax](https://developer.mozilla.org/en-US/docs/Web/API/EXT_blend_minmax)
- [EXT_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_float)
- [EXT_color_buffer_half_float](Web-API-EXT_color_buffer_half_float--1ee0075a4a.md)
- [EXT_disjoint_timer_query](Web-API-EXT_disjoint_timer_query--971b6076a4.md)
- [EXT_float_blend](Web-API-EXT_float_blend--82b4333246.md) *[experimental]*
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

### Events

- [webglcontextlost](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event)
- [webglcontextrestored](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event)
- [webglcontextcreationerror](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextcreationerror_event)

### Constants and types

- [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md)
- [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

### WebGL 2

WebGL 2 is a major update to WebGL which is provided through the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) interface. It is based on OpenGL ES 3.0 and new features include:

- [3D textures](Web-API-WebGL2RenderingContext-texImage3D--bb4867d209.md),
- [Sampler objects](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler),
- [Uniform Buffer objects](Web-API-WebGL2RenderingContext--17c46985b8.md),
- [Sync objects](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync),
- [Query objects](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery),
- [Transform Feedback objects](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback),
- Promoted extensions that are now core to WebGL 2: [Vertex Array objects](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject), [instancing](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md), [multiple render targets](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawBuffers), [fragment depth](https://developer.mozilla.org/en-US/docs/Web/API/EXT_frag_depth).

See also the blog post ["WebGL 2 lands in Firefox"](https://hacks.mozilla.org/2017/01/webgl-2-lands-in-firefox/) and [webglsamples.org/WebGL2Samples](https://webglsamples.org/WebGL2Samples/) for a few demos.

## Guides and tutorials

Below, you'll find an assortment of guides to help you learn WebGL concepts and tutorials that offer step-by-step lessons and examples.

### Guides

- [Data in WebGL](Web-API-WebGL_API-Data--f01b3e84ad.md)
  - : A guide to variables, buffers, and other types of data used when writing WebGL code.
- [WebGL best practices](Web-API-WebGL_API-WebGL_best_practices--b84cebf1a5.md)
  - : Tips and suggestions to help you improve the quality, performance, and reliability of your WebGL content.
- [Using extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md)
  - : A guide to using WebGL extensions.

### Tutorials

- [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md)
  - : A beginner's guide to WebGL core concepts. A good place to start if you don't have previous WebGL experience.

### Examples

- [A basic 2D WebGL animation example](Web-API-WebGL_API-Basic_2D_animation_example--7b0b78dc86.md)
  - : This example demonstrates the simple animation of a one-color shape. Topics examined are adapting to [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) differences, a function to build shader programs from sets of multiple shaders, and the basics of drawing in WebGL.
- [WebGL by example](Web-API-WebGL_API-By_example--437400fc0b.md)
  - : A series of live samples with short explanations that showcase WebGL concepts and capabilities. The examples are sorted according to topic and level of difficulty, covering the WebGL rendering context, shader programming, textures, geometry, user interaction, and more.

### Advanced tutorials

- [Compressed texture formats](Web-API-WebGL_API-Compressed_texture_formats--7ac86d689c.md)
  - : How to enable and use compressed texture formats for better memory performance.
- [WebGL model view projection](Web-API-WebGL_API-WebGL_model_view_projection--b8f6a6a56f.md)
  - : A detailed explanation of the three core matrices that are typically used to represent a 3D object view: the model, view and projection matrices.
- [Matrix math for the web](Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md)
  - : A useful guide to how 3D transform matrices work, and can be used on the web — both for WebGL calculations and in CSS transforms.

## Resources

- [Khronos WebGL site](https://www.khronos.org/webgl/) The main website for WebGL at the Khronos Group.
- [WebGL Fundamentals](https://web.dev/articles/webgl-fundamentals) A basic tutorial with fundamentals of WebGL.
- [Raw WebGL: An introduction to WebGL](https://www.youtube.com/embed/H4c8t6myAWU/?feature=player_detailpage) A talk by Nick Desaulniers that introduces the basics of WebGL.
- [WebGL Academy](https://www.webglacademy.com/) An HTML/JavaScript editor with tutorials to learn basics of webgl programming.
- [WebGL Stats](https://webglreport.com/) A site with statistics about WebGL capabilities in browsers on different platforms.

### Libraries

- [three.js](https://threejs.org/) is an open-source, fully featured 3D WebGL library.
- [Babylon.js](https://www.babylonjs.com/) is a powerful, simple, and open game and 3D rendering engine packed into a friendly JavaScript framework.
- [Pixi.js](https://pixijs.com/) is a fast, open-source 2D WebGL renderer.
- [Phaser](https://phaser.io/) is a fast, free and fun open source framework for Canvas and WebGL powered browser games.
- [PlayCanvas](https://playcanvas.com/) is an open-source game engine.
- [glMatrix](https://github.com/toji/gl-matrix) is a JavaScript matrix and vector library for high-performance WebGL apps.
- [twgl](https://twgljs.org/) is a library for making webgl less verbose.
- [RedGL](https://github.com/redcamel/RedGL2) is an open-source 3D WebGL library.
- [vtk.js](https://kitware.github.io/vtk-js/) is a JavaScript library for scientific visualization in your browser.
- [webgl-lint](https://greggman.github.io/webgl-lint/) will help find errors in your WebGL code and provide useful info

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API)

### Compatibility notes

In addition to the browser, the GPU itself also needs to support the feature. So, for example, S3 Texture Compression (S3TC) is only available on Tegra-based tablets. Most browsers make the WebGL context available through the `webgl` context name, but older ones need `experimental-webgl` as well. In addition, the upcoming [WebGL 2](Web-API-WebGL2RenderingContext--17c46985b8.md) is fully backwards-compatible and will have the context name `webgl2`.

### Gecko notes

#### WebGL debugging and testing

Firefox provides two preferences available which let you control the capabilities of WebGL for testing purposes:

- `webgl.min_capability_mode`
  - : A Boolean property that, when `true`, enables a minimum capability mode. When in this mode, WebGL is configured to only support the bare minimum feature set and capabilities required by the WebGL specification. This lets you ensure that your WebGL code will work on any device or browser, regardless of their capabilities. This is `false` by default.
- `webgl.disable_extensions`
  - : A Boolean property that, when `true`, disables all WebGL extensions. This is `false` by default.

## See also

- [Canvas API](Web-API-Canvas_API--69725bfffc.md)
- [Compatibility info about WebGL extensions](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getSupportedExtensions#browser_compatibility)
