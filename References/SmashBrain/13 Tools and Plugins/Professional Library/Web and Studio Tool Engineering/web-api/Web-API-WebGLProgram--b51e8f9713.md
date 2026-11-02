---
title: MDN — WebGLProgram
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLProgram
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed0ec77de0eef390e3f21a5a2bba319948b8abc9641c78aca93de55bccaab0f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — WebGLProgram

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: getProgramParameter() method](Web-API-WebGLRenderingContext-getProgramParameter--a4c8fa533d.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLProgram) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglprogram/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglprogram/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebGLProgram`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLProgram`** is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and is a combination of two compiled [WebGLShader](https://developer.mozilla.org/en-US/docs/Web/API/WebGLShader)s consisting of a vertex shader and a fragment shader (both written in GLSL).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLProgram)

To create a `WebGLProgram`, call the GL context's [createProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createProgram) function. After attaching the shader programs using [attachShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/attachShader), you link them into a usable program. This is shown in the code below.

```js
const program = gl.createProgram();

// Attach pre-existing shaders
gl.attachShader(program, vertexShader);
gl.attachShader(program, fragmentShader);

gl.linkProgram(program);

if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
  const info = gl.getProgramInfoLog(program);
  throw new Error(`Could not compile WebGL program. \n\n${info}`);
}
```

See [WebGLShader](https://developer.mozilla.org/en-US/docs/Web/API/WebGLShader) for information on creating the `vertexShader` and `fragmentShader` in the above example.

## Examples

### Using the program

The steps to actually do some work with the program involve telling the GPU to use the program, bind the appropriate data and configuration options, and finally draw something to the screen.

```js
// Use the program
gl.useProgram(program);

// Bind existing attribute data
gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
gl.enableVertexAttribArray(attributeLocation);
gl.vertexAttribPointer(attributeLocation, 3, gl.FLOAT, false, 0, 0);

// Draw a single triangle
gl.drawArrays(gl.TRIANGLES, 0, 3);
```

### Deleting the program

If there is an error linking the program or you wish to delete an existing program, then it is as simple as running [WebGLRenderingContext.deleteProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteProgram). This frees the memory of the linked program.

```js
gl.deleteProgram(program);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLProgram)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLProgram)

## See also

- [WebGLShader](https://developer.mozilla.org/en-US/docs/Web/API/WebGLShader)
- [WebGLRenderingContext.attachShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/attachShader)
- [WebGLRenderingContext.compileShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compileShader)
- [WebGLRenderingContext.createProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createProgram)
- [WebGLRenderingContext.createShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createShader)
- [WebGLRenderingContext.deleteProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteProgram)
- [WebGLRenderingContext.deleteShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteShader)
- [WebGLRenderingContext.detachShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/detachShader)
- [WebGLRenderingContext.getAttachedShaders()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getAttachedShaders)
- [WebGLRenderingContext.getProgramParameter()](Web-API-WebGLRenderingContext-getProgramParameter--a4c8fa533d.md)
- [WebGLRenderingContext.getProgramInfoLog()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getProgramInfoLog)
- [WebGLRenderingContext.getShaderParameter()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderParameter)
- [WebGLRenderingContext.getShaderPrecisionFormat()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderPrecisionFormat)
- [WebGLRenderingContext.getShaderInfoLog()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderInfoLog)
- [WebGLRenderingContext.getShaderSource()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderSource)
- [WebGLRenderingContext.isProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isProgram)
- [WebGLRenderingContext.isShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isShader)
- [WebGLRenderingContext.linkProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/linkProgram)
- [WebGLRenderingContext.shaderSource()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/shaderSource)
- [WebGLRenderingContext.useProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/useProgram)
- [WebGLRenderingContext.validateProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/validateProgram)
