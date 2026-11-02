---
title: 'MDN — WebGL2RenderingContext: uniform[1234][uif][v]() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/uniform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9fd8003eff608897bb68cafc863c4a5fcf9cc577f2caac92f8cd397faa737ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — WebGL2RenderingContext: uniform[1234][uif][v]() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: uniform1234fiv() method](Web-API-WebGLRenderingContext-uniform--aac41a67b8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) · [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) · [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/uniform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/uniform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/uniform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.uniform1ui`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.uniform[1234][uif][v]()`**
methods of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specify values of
uniform variables.

The names of these methods are formed by:

- The number of components in the uniform variable (1, 2, 3, or 4).
- The type of the uniform variable (`i` for integer, `f` for float, `ui` for unsigned integer).
- The presence of a vector (`v`) suffix for vector types.

They can be matched by the regex `uniform[1234](u?i|f)v?`.

Most of these signatures are inherited from the [WebGL 1 API](Web-API-WebGLRenderingContext-uniform--aac41a67b8.md). WebGL 2 adds the unsigned integer versions, and the additional `srcOffset` and `srcLength` parameters to the vector methods.

## Syntax

```js-nolint
uniform1ui(location, v0)
uniform2ui(location, v0, v1)
uniform3ui(location, v0, v1, v2)
uniform4ui(location, v0, v1, v2, v3)

uniform1fv(location, data)
uniform1fv(location, data, srcOffset)
uniform1fv(location, data, srcOffset, srcLength)

uniform2fv(location, data)
uniform2fv(location, data, srcOffset)
uniform2fv(location, data, srcOffset, srcLength)

uniform3fv(location, data)
uniform3fv(location, data, srcOffset)
uniform3fv(location, data, srcOffset, srcLength)

uniform4fv(location, data)
uniform4fv(location, data, srcOffset)
uniform4fv(location, data, srcOffset, srcLength)

uniform1iv(location, data)
uniform1iv(location, data, srcOffset)
uniform1iv(location, data, srcOffset, srcLength)

uniform2iv(location, data)
uniform2iv(location, data, srcOffset)
uniform2iv(location, data, srcOffset, srcLength)

uniform3iv(location, data)
uniform3iv(location, data, srcOffset)
uniform3iv(location, data, srcOffset, srcLength)

uniform4iv(location, data)
uniform4iv(location, data, srcOffset)
uniform4iv(location, data, srcOffset, srcLength)

uniform1uiv(location, data)
uniform1uiv(location, data, srcOffset)
uniform1uiv(location, data, srcOffset, srcLength)

uniform2uiv(location, data)
uniform2uiv(location, data, srcOffset)
uniform2uiv(location, data, srcOffset, srcLength)

uniform3uiv(location, data)
uniform3uiv(location, data, srcOffset)
uniform3uiv(location, data, srcOffset, srcLength)

uniform4uiv(location, data)
uniform4uiv(location, data, srcOffset)
uniform4uiv(location, data, srcOffset, srcLength)
```

### Parameters

- `location`
  - : A [WebGLUniformLocation](https://developer.mozilla.org/en-US/docs/Web/API/WebGLUniformLocation) object containing the location of the uniform
    attribute to modify.
- `data`, `v0`, `v1`, `v2`, `v3`
  - : A new value to be used for the uniform variable. Possible types:
    - A [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) for unsigned integer values (methods with `ui`), for integer values (methods with `i`), or for floats (methods with `f`).
    - A [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) (or an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of unsigned integer numbers) for unsigned integer vector methods (methods with `uiv`).
    - An [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) (or an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of integer numbers) for integer vector methods (methods with `iv`).
    - A [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (or an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of numbers) for floating point vector methods (methods with `fv`).
- `srcOffset` *[optional]*
  - : A non-negative integer specifying the index of the first element in the `data` array to be used. Defaults to `0`.
- `srcLength` *[optional]*
  - : A non-negative integer specifying the number of elements in the `data` array to be used. Defaults to `0`, which gets treated as `data.length - srcOffset`. `srcOffset + srcLength` must be less than or equal to `data.length`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/uniform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/uniform)

## See also

- [`WebGLRenderingContext.uniform[1234][fi][v]()`](Web-API-WebGLRenderingContext-uniform--aac41a67b8.md)
