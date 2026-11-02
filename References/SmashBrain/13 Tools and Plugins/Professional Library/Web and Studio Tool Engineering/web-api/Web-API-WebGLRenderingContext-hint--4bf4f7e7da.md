---
title: 'MDN — WebGLRenderingContext: hint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/hint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b9531229639302fcaaea94f07523f33e2223ba1a4d57e11db0e50f5bcae453e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — WebGLRenderingContext: hint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_standard_derivatives extension](Web-API-OES_standard_derivatives--44bba3cb7b.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/hint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/hint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/hint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.hint`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.hint()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies hints for certain
behaviors. The interpretation of these hints depend on the implementation.

## Syntax

```js-nolint
hint(target, mode)
```

### Parameters

- `target`
  - : Sets which behavior to be controlled. Possible values:
    - `gl.GENERATE_MIPMAP_HINT`
      - : Quality of filtering when generating
        mipmap images with [WebGLRenderingContext.generateMipmap()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/generateMipmap).

    When using the [OES_standard_derivatives](Web-API-OES_standard_derivatives--44bba3cb7b.md) extension:
    - `ext.FRAGMENT_SHADER_DERIVATIVE_HINT_OES`
      - : Accuracy of the
        derivative calculation for the GLSL built-in functions: `dFdx`,
        `dFdy`, and `fwidth`.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.FRAGMENT_SHADER_DERIVATIVE_HINT`
      - : Same as `ext.FRAGMENT_SHADER_DERIVATIVE_HINT_OES`

- `mode`
  - : Sets the behavior. The default value is `gl.DONT_CARE`. The possible
    values are:
    - `gl.FASTEST`: The most efficient behavior should be used.
    - `gl.NICEST`: The most correct or the highest quality option should be
      used.
    - `gl.DONT_CARE`: There is no preference for this behavior.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The following example hints that the quality of filtering when generating mipmap images
should be most efficient instead of the best quality.

```js
gl.hint(gl.GENERATE_MIPMAP_HINT, gl.FASTEST);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/hint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/hint)

## See also

- [WebGLRenderingContext.generateMipmap()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/generateMipmap)
- [OES_standard_derivatives](Web-API-OES_standard_derivatives--44bba3cb7b.md)
