---
title: MDN — OES_standard_derivatives extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OES_standard_derivatives
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d23581f1b60a1e0c9fe03f63cd5a83d564ac3ed37dbb9fe81306b9f977629ec0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — OES_standard_derivatives extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGLRenderingContext: hint() method](Web-API-WebGLRenderingContext-hint--4bf4f7e7da.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OES_standard_derivatives) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_standard_derivatives/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/oes_standard_derivatives/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.OES_standard_derivatives`

## Reference text

The **`OES_standard_derivatives`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and adds the GLSL derivative functions `dFdx`, `dFdy`, and `fwidth`.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is only available to [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts. In [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md), the functionality of this extension is available on the WebGL2 context by default. In WebGL 2, the constant is available as `gl.FRAGMENT_SHADER_DERIVATIVE_HINT` and it requires GLSL `#version 300 es`.

## Constants

This extension exposes one new constant, which can be used in the [hint()](Web-API-WebGLRenderingContext-hint--4bf4f7e7da.md) and [getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) methods.

- `ext.FRAGMENT_SHADER_DERIVATIVE_HINT_OES`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the accuracy of the derivative calculation for the GLSL built-in functions: `dFdx`, `dFdy`, and `fwidth`.

## GLSL built-in functions

The following new functions can be used in GLSL shader code, if this extension is enabled:

```c
genType dFdx(genType p)
genType dFdy(genType p)
genType fwidth(genType p)
```

- `dFdx()`
  - : Returns the derivative in `x` using local differencing for the input argument `p`.
- `dFdy()`
  - : Returns the derivative in `y` using local differencing for the input argument `p`.
- `fwidth()`
  - : Returns the sum of the absolute derivative in `x` and `y` using local differencing for the input argument `p`. That is, `abs(dFdx(p)) + abs(dFdy(p))`.

`dFdx()` and `dFdy()` are commonly used to estimate the filter width used to anti-alias procedural textures.

## Examples

Enabling the extensions:

```js
gl.getExtension("OES_standard_derivatives");
gl.getExtension("EXT_shader_texture_lod");
```

Shader code that avoids artifacts when wrapping texture coordinates:

```html
<script type="x-shader/x-fragment">
  #extension GL_EXT_shader_texture_lod : enable
  #extension GL_OES_standard_derivatives : enable

  uniform sampler2D myTexture;
  varying vec2 texCoord;

  void main(){
    gl_FragColor = texture2DGradEXT(myTexture, mod(texCoord, vec2(0.1, 0.5)),
                                    dFdx(texCoord), dFdy(texCoord));
  }
</script>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_standard_derivatives)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OES_standard_derivatives)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [EXT_shader_texture_lod](https://developer.mozilla.org/en-US/docs/Web/API/EXT_shader_texture_lod)
