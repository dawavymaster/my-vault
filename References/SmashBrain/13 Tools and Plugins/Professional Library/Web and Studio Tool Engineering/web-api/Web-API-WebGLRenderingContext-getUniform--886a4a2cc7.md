---
title: 'MDN — WebGLRenderingContext: getUniform() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c76b8d779dc1dc31ae5e130cd1f785960bb785257986329abeb721adfcf679c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 422
---

# MDN — WebGLRenderingContext: getUniform() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) · [WebGLRenderingContext: getActiveUniform() method](Web-API-WebGLRenderingContext-getActiveUniform--c1ade01c23.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getuniform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getuniform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getUniform`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getUniform()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns the value of a uniform
variable at a given location.

## Syntax

```js-nolint
getUniform(program, location)
```

### Parameters

- `program`
  - : A [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) containing the uniform attribute.
- `location`
  - : A [WebGLUniformLocation](https://developer.mozilla.org/en-US/docs/Web/API/WebGLUniformLocation) object containing the location of the uniform
    attribute to get.

### Return value

The returned type depends on the uniform type:

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col">Uniform type</th>
      <th scope="col">Returned type</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th colspan="2">WebGL 1 only</th>
    </tr>
    <tr>
      <td><code>boolean</code></td>
      <td>[GLBoolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
    </tr>
    <tr>
      <td><code>int</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
    </tr>
    <tr>
      <td><code>float</code></td>
      <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
    </tr>
    <tr>
      <td><code>vec2</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 2 elements)</td>
    </tr>
    <tr>
      <td><code>ivec2</code></td>
      <td>[Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) (with 2 elements)</td>
    </tr>
    <tr>
      <td><code>bvec2</code></td>
      <td>
        [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLBoolean](Web-API-WebGL_API-Types--fcae344f99.md) (with 2
        elements)
      </td>
    </tr>
    <tr>
      <td><code>vec3</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 3 elements)</td>
    </tr>
    <tr>
      <td><code>ivec3</code></td>
      <td>[Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) (with 3 elements)</td>
    </tr>
    <tr>
      <td><code>bvec3</code></td>
      <td>
        [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLBoolean](Web-API-WebGL_API-Types--fcae344f99.md) (with 3
        elements)
      </td>
    </tr>
    <tr>
      <td><code>vec4</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 4 elements)</td>
    </tr>
    <tr>
      <td><code>ivec4</code></td>
      <td>[Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) (with 4 elements)</td>
    </tr>
    <tr>
      <td><code>bvec4</code></td>
      <td>
        [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLBoolean](Web-API-WebGL_API-Types--fcae344f99.md) (with 4
        elements)
      </td>
    </tr>
    <tr>
      <td><code>mat2</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 4 elements)</td>
    </tr>
    <tr>
      <td><code>mat3</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 9 elements)</td>
    </tr>
    <tr>
      <td><code>mat4</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 16 elements)</td>
    </tr>
    <tr>
      <td><code>sampler2D</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
    </tr>
    <tr>
      <td><code>samplerCube</code></td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
    </tr>
    <tr>
      <th colspan="2">Additionally available in WebGL 2</th>
    </tr>
    <tr>
      <td><code>uint</code></td>
      <td>[GLuint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
    </tr>
    <tr>
      <td><code>uvec2</code></td>
      <td>[Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) (with 2 elements)</td>
    </tr>
    <tr>
      <td><code>uvec3</code></td>
      <td>[Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) (with 3 elements)</td>
    </tr>
    <tr>
      <td><code>uvec4</code></td>
      <td>[Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) (with 4 elements)</td>
    </tr>
    <tr>
      <td><code>mat2x3</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 6 elements)</td>
    </tr>
    <tr>
      <td><code>mat2x4</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 8 elements)</td>
    </tr>
    <tr>
      <td><code>mat3x2</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 6 elements)</td>
    </tr>
    <tr>
      <td><code>mat3x4</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 12 elements)</td>
    </tr>
    <tr>
      <td><code>mat4x2</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 8 elements)</td>
    </tr>
    <tr>
      <td><code>mat4x3</code></td>
      <td>[Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) (with 12 elements)</td>
    </tr>
    <tr>
      <td>any sampler type</td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
    </tr>
  </tbody>
</table>

## Examples

```js
const loc = gl.getUniformLocation(program, "u_foobar");
gl.getUniform(program, loc);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniform)

## See also

- [WebGLUniformLocation](https://developer.mozilla.org/en-US/docs/Web/API/WebGLUniformLocation)
- [WebGLRenderingContext.getActiveUniform()](Web-API-WebGLRenderingContext-getActiveUniform--c1ade01c23.md)
