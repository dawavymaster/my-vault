---
title: MDN — EXT_disjoint_timer_query extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0869e0fb24f16f4ae1b7cdfe34e77ab8e819bfdcebb9bfbb957c5910bd1701b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — EXT_disjoint_timer_query extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Using WebGL extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_disjoint_timer_query/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_disjoint_timer_query/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.EXT_disjoint_timer_query`

## Reference text

The **EXT_disjoint_timer_query** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and provides a way to measure the duration of a set of GL commands, without stalling the rendering pipeline.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension should be available in [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts only. [EXT_disjoint_timer_query_webgl2](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query_webgl2) is available in [WebGL 2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts.
>
> In WebGL 2, the OpenGL method `getQueryObject()` is renamed to [WebGL2RenderingContext.getQueryParameter](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getQueryParameter).
> In WebGL 2, other queries (such as occlusion queries and primitive queries) are possible using [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery) objects.

## Types

This extension exposes a new type:

- `GLuint64EXT`
  - : Unsigned 64-bit integer number.

## Constants

This extension exposes seven new constants.

- `ext.QUERY_COUNTER_BITS_EXT`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the number of bits used to hold the query result for the given target.
- `ext.CURRENT_QUERY_EXT`
  - : A [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery) object, which is the currently active query for the given target.
- `ext.QUERY_RESULT_EXT`
  - : A [GLuint64EXT](Web-API-WebGL_API-Types--fcae344f99.md) containing the query result.
- `ext.QUERY_RESULT_AVAILABLE_EXT`
  - : A [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating whether or not a query result is available.
- `ext.TIME_ELAPSED_EXT`
  - : Elapsed time (in nanoseconds).
- `ext.TIMESTAMP_EXT`
  - : The current time.
- `ext.GPU_DISJOINT_EXT`
  - : A [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating whether or not the GPU performed any disjoint operation.

## Instance methods

This extension exposes eight new methods.

- [ext.createQueryEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/createQueryEXT)
  - : Creates a new [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery).
- [ext.deleteQueryEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/deleteQueryEXT)
  - : Deletes a given [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery).
- [ext.isQueryEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/isQueryEXT)
  - : Returns `true` if a given object is a valid [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery).
- [ext.beginQueryEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/beginQueryEXT)
  - : The timer starts when all commands prior to `beginQueryEXT` have been fully executed.
- [ext.endQueryEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/endQueryEXT)
  - : The timer stops when all commands prior to `endQueryEXT` have been fully executed.
- [ext.queryCounterEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/queryCounterEXT)
  - : Records the current time into the corresponding query object.
- [ext.getQueryEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/getQueryEXT)
  - : Returns information about a query target.
- [ext.getQueryObjectEXT()](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query/getQueryObjectEXT)
  - : Return the state of a query object.

## Examples

```js
const ext = gl.getExtension("EXT_disjoint_timer_query");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_disjoint_timer_query)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
