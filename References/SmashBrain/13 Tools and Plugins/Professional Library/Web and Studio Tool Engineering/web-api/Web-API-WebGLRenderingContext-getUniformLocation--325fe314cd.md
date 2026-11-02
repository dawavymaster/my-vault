---
title: 'MDN — WebGLRenderingContext: getUniformLocation() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniformLocation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b2cd25c2f361badb162860f01fc25635b368989c1a3e31d5565fa0cee87becc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 709
---

# MDN — WebGLRenderingContext: getUniformLocation() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: getActiveUniform() method](Web-API-WebGLRenderingContext-getActiveUniform--c1ade01c23.md) · [WebGLRenderingContext: getError() method](Web-API-WebGLRenderingContext-getError--4c49d9ade0.md) · [WebGLRenderingContext: getUniform() method](Web-API-WebGLRenderingContext-getUniform--886a4a2cc7.md) · [WebGLRenderingContext: uniform1234fiv() method](Web-API-WebGLRenderingContext-uniform--aac41a67b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniformLocation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getuniformlocation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getuniformlocation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getUniformLocation`

## Reference text

*[worker availability: see upstream page]*

Part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md), the [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) method
**`getUniformLocation()`** returns the location of a
specific **uniform** variable which is part of a given
[WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).

The uniform variable is returned as a
[WebGLUniformLocation](https://developer.mozilla.org/en-US/docs/Web/API/WebGLUniformLocation) object, which is an opaque identifier used to
specify where in the GPU's memory that uniform variable is located.

Once you have the uniform's location, you can access the uniform itself using one of
the other uniform access methods, passing in the uniform location as one of the
inputs:

- [getUniform()](Web-API-WebGLRenderingContext-getUniform--886a4a2cc7.md)
  - : Returns the value of the uniform at the given location.
- [`WebGLRenderingContext.uniform[1234][fi][v]()`](Web-API-WebGLRenderingContext-uniform--aac41a67b8.md)
  - : Sets the uniform's value to the specified value, which may be a single floating
    point or integer number, or a 2-4 component vector specified either as a list of
    values or as a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) or [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md).
- [`WebGLRenderingContext.uniformMatrix[234][fv]()`](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/uniformMatrix)
  - : Sets the uniform's value to the specified matrix, possibly with transposition. The
    value is represented as a sequence of `GLfloat` values or as a
    `Float32Array`.

The uniform itself is declared in the shader program using GLSL.

## Syntax

```js-nolint
getUniformLocation(program, name)
```

### Parameters

- `program`
  - : The [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) in which to locate the specified uniform variable.
- `name`
  - : A string specifying the name of the uniform variable whose
    location is to be returned. The name can't have any whitespace in it, and you
    can't use this function to get the location of any uniforms starting with the
    reserved string `"gl_"`, since those are internal to the WebGL
    layer.

    The possible values correspond to the uniform names returned by
    [getActiveUniform](Web-API-WebGLRenderingContext-getActiveUniform--c1ade01c23.md); see
    that function for specifics on how declared uniforms map to uniform location
    names.

    Additionally, for uniforms declared as arrays, the following names are also
    valid:
    - The uniform name without the `[0]` suffix. E.g. the location
      returned for `arrayUniform` is equivalent to the one for
      `arrayUniform[0]`.
    - The uniform name indexed with an integer. E.g. the location returned for
      `arrayUniform[2]` would point directly to the third entry of
      the `arrayUniform` uniform.

### Return value

A [WebGLUniformLocation](https://developer.mozilla.org/en-US/docs/Web/API/WebGLUniformLocation) value indicating the location of the named
variable, if it exists. If the specified variable doesn't exist, [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) is
returned instead.

The `WebGLUniformLocation` is an opaque value used to uniquely identify the
location in the GPU's memory at which the uniform variable is located. With this value
in hand, you can call other WebGL methods to access the value of the uniform variable.

> [!NOTE]
> The `WebGLUniformLocation` type is compatible with the
> `GLint` type when specifying the index or location of a uniform
> attribute.

### Errors

The following errors may occur; to check for errors after
`getUniformLocation()` returns, call
[getError()](Web-API-WebGLRenderingContext-getError--4c49d9ade0.md).

- `GL_INVALID_VALUE`
  - : The `program` parameter is not a value or object generated by WebGL.
- `GL_INVALID_OPERATION`
  - : The `program` parameter doesn't correspond to a GLSL program generated
    by WebGL, or the specified program hasn't been linked successfully.

## Examples

In this example, taken from the `animateScene()` method in the article [A basic 2D WebGL animation example](Web-API-WebGL_API-Basic_2D_animation_example--7b0b78dc86.md), obtains the locations of three uniforms from
the shading program, then sets the value of each of the three uniforms.

```js
gl.useProgram(shaderProgram);

uScalingFactor = gl.getUniformLocation(shaderProgram, "uScalingFactor");
uGlobalColor = gl.getUniformLocation(shaderProgram, "uGlobalColor");
uRotationVector = gl.getUniformLocation(shaderProgram, "uRotationVector");

gl.uniform2fv(uScalingFactor, currentScale);
gl.uniform2fv(uRotationVector, currentRotation);
gl.uniform4fv(uGlobalColor, [0.1, 0.7, 0.2, 1.0]);
```

> [!NOTE]
> This code snippet is taken from [the function `animateScene()`](Web-API-WebGL_API-Basic_2D_animation_example--7b0b78dc86.md) in "A basic 2D WebGL animation example."
> See that article for the full sample and to see the resulting animation in action.

After setting the current shading program to `shaderProgram`, this code
fetches the three uniforms `"uScalingFactor"`, `"uGlobalColor"`,
and `"uRotationVector"`, calling `getUniformLocation()` once for
each uniform.

Then the three uniforms' values are set:

- The `uScalingFactor` uniform — a 2-component vertex — receives the
  horizontal and vertical scaling factors from the variable
  `currentScale`.
- The uniform `uRotationVector` is set to the contents of the variable
  `currentRotation`. This, too, is a 2-component vertex.
- Finally, the uniform `uGlobalColor` is set to the color
  `[0.1, 0.7, 0.2, 1.0]`, the components in this 4-component vector
  represent the values of red, green, blue, and alpha, respectively.

Having done this, the next time the shading functions are called, their own variables
named `uScalingFactor`, `uGlobalColor`, and
`uRotationVector` will all have the values provided by the JavaScript code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniformLocation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getUniformLocation)

## See also

- [WebGLRenderingContext.getAttribLocation()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getAttribLocation)
- [WebGLRenderingContext.getActiveUniform()](Web-API-WebGLRenderingContext-getActiveUniform--c1ade01c23.md)
- [WebGLUniformLocation](https://developer.mozilla.org/en-US/docs/Web/API/WebGLUniformLocation)
