---
title: MDN — ANGLE_instanced_arrays
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4c3aa58b4d181b64807390c3aac7dfc58bbf4f7da14c96f9a4799b7736b5a829
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 295
---

# MDN — ANGLE_instanced_arrays

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays: drawArraysInstancedANGLE() method](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md) · [ANGLE_instanced_arrays: drawElementsInstancedANGLE() method](Web-API-ANGLE_instanced_arrays-drawElementsInstancedANGLE--c25b053a57.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL2RenderingContext: drawArraysInstanced() method](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md) · [WebGL2RenderingContext: drawElementsInstanced() method](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/angle_instanced_arrays/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/angle_instanced_arrays/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ANGLE_instanced_arrays`

## Reference text

The **`ANGLE_instanced_arrays`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and allows you to draw the same object, or groups of similar objects multiple times, if they share the same vertex data, primitive count and type.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is only available to [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts. In [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md), the functionality of this extension is available on the WebGL2 context by default and the constants and methods are available without the `ANGLE_` suffix.
>
> Despite the name "ANGLE", this extension works on any device if the hardware supports it and not just on Windows when using the ANGLE library. "ANGLE" just indicates that this extension has been written by the ANGLE library authors.

## Constants

This extension exposes one new constant, which can be used in the [gl.getVertexAttrib()](Web-API-WebGLRenderingContext-getVertexAttrib--b1722774b6.md) method:

- `ext.VERTEX_ATTRIB_ARRAY_DIVISOR_ANGLE`
  - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) describing the frequency divisor used for instanced rendering when used in the [gl.getVertexAttrib()](Web-API-WebGLRenderingContext-getVertexAttrib--b1722774b6.md) as the `pname` parameter.

## Instance methods

This extension exposes three new methods.

- [ext.drawArraysInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md)
  - : Behaves identically to [gl.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md) except that multiple instances of the range of elements are executed, and the instance advances for each iteration.
- [ext.drawElementsInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawElementsInstancedANGLE--c25b053a57.md)
  - : Behaves identically to [gl.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md) except that multiple instances of the set of elements are executed and the instance advances between each set.
- [ext.vertexAttribDivisorANGLE()](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays/vertexAttribDivisorANGLE)
  - : Modifies the rate at which generic vertex attributes advance when rendering multiple instances of primitives with [ext.drawArraysInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md) and [ext.drawElementsInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawElementsInstancedANGLE--c25b053a57.md).

## Examples

The following example shows how to draw a given geometry multiple times with a single draw call.

> [!WARNING]
> The following is educational, not production level code. It should generally be avoided to construct data / buffers within the rendering loop or right before use.

```js
// enable the extension
const ext = gl.getExtension("ANGLE_instanced_arrays");

// binding the geometry buffer as usual
gl.bindBuffer(gl.ARRAY_BUFFER, geometryVertexBuffer);
gl.enableVertexAttribArray(vertexPositionAttributeLocation);
gl.vertexAttribPointer(
  vertexPositionAttributeLocation,
  3,
  gl.FLOAT,
  false,
  0,
  0,
);

// build position buffer
const instancePositions = [];
for (const instance of instances) {
  instancePositions.push(
    instance.position.x,
    instance.position.y,
    instance.position.z,
  );
}
const instancePositionBuffer = createWebGLBufferFromData(instancePositions);

// binding the instance position buffer as you would with any attribute
gl.bindBuffer(gl.ARRAY_BUFFER, instancePositionBuffer);
gl.enableVertexAttribArray(instancePositionAttributeLocation);
gl.vertexAttribPointer(
  instancePositionAttributeLocation,
  3,
  gl.FLOAT,
  false,
  0,
  0,
);

// mark the attribute as instanced and advance it every single(1) instance rather than every vertex
ext.vertexAttribDivisorANGLE(instancePositionAttributeLocation, 1);

// draw geometry for each instance
ext.drawArraysInstancedANGLE(
  gl.TRIANGLES,
  0,
  numGeometryVertices,
  instances.length,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGL2RenderingContext.drawArraysInstanced()](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md)
- [WebGL2RenderingContext.drawElementsInstanced()](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md)
- [WebGL2RenderingContext.vertexAttribDivisor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribDivisor)
