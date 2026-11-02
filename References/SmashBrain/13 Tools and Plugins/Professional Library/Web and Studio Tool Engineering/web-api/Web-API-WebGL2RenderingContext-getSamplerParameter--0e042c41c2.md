---
title: 'MDN — WebGL2RenderingContext: getSamplerParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getSamplerParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3924c97b1d9537a4991a960fe1b62a2e906de17a456297c28ee68181eb7512b1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — WebGL2RenderingContext: getSamplerParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getSamplerParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getsamplerparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getsamplerparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.getSamplerParameter`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.getSamplerParameter()`** method
of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) returns parameter
information of a [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler) object.

## Syntax

```js-nolint
getSamplerParameter(sampler, pname)
```

### Parameters

- `sampler`
  - : A [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler) object.
- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying which information to return. Possible values:
    - `gl.TEXTURE_COMPARE_FUNC`: Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating
      the texture comparison function.
    - `gl.TEXTURE_COMPARE_MODE`: Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating
      the texture comparison mode.
    - `gl.TEXTURE_MAG_FILTER`: Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating
      the texture magnification filter.
    - `gl.TEXTURE_MAX_LOD`: Returns a [GLfloat](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
      maximum level-of-detail value.
    - `gl.TEXTURE_MIN_FILTER`: Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating
      the texture minification filter
    - `gl.TEXTURE_MIN_LOD`: Returns a [GLfloat](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
      minimum level-of-detail value.
    - `gl.TEXTURE_WRAP_R`: Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
      texture wrapping function for the texture coordinate r.
    - `gl.TEXTURE_WRAP_S`: Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
      texture wrapping function for the texture coordinate s.
    - `gl.TEXTURE_WRAP_T`: Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
      texture wrapping function for the texture coordinate t.

### Return value

Depends on the `pname` parameter, either a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) or a
[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md).

## Examples

```js
const sampler = gl.createSampler();
gl.getSamplerParameter(sampler, gl.TEXTURE_COMPARE_FUNC);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getSamplerParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getSamplerParameter)

## See also

- [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler)
