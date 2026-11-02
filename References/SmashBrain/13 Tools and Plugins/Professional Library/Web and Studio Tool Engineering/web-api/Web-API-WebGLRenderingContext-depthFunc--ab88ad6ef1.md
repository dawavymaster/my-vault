---
title: 'MDN — WebGLRenderingContext: depthFunc() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/depthFunc
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 083945c52bca162ea90c5276003eb38aa472bd0d44b81a28254468604b78f330
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — WebGLRenderingContext: depthFunc() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: disable() method](Web-API-WebGLRenderingContext-disable--0318c31da4.md) · [WebGLRenderingContext: enable() method](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/depthFunc) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/depthfunc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/depthfunc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.depthFunc`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.depthFunc()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies a function that compares
incoming pixel depth to the current depth buffer value.

## Syntax

```js-nolint
depthFunc(func)
```

### Parameters

- `func`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the depth comparison function, which sets the
    conditions under which the pixel will be drawn. The default value is
    `gl.LESS`. Possible values are:
    - `gl.NEVER` (never pass)
    - `gl.LESS` (pass if the incoming value is less than the depth buffer
      value)
    - `gl.EQUAL` (pass if the incoming value equals the depth buffer value)
    - `gl.LEQUAL` (pass if the incoming value is less than or equal to the
      depth buffer value)
    - `gl.GREATER` (pass if the incoming value is greater than the depth
      buffer value)
    - `gl.NOTEQUAL` (pass if the incoming value is not equal to the depth
      buffer value)
    - `gl.GEQUAL` (pass if the incoming value is greater than or equal to
      the depth buffer value)
    - `gl.ALWAYS` (always pass)

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The depth testing is disabled by default. To enable or disable depth testing, use the
[enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) and
[disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md) methods with the argument
`gl.DEPTH_TEST`.

```js
gl.enable(gl.DEPTH_TEST);
gl.depthFunc(gl.NEVER);
```

To check the current depth function, query the `DEPTH_FUNC` constant.

```js
gl.getParameter(gl.DEPTH_FUNC) === gl.NEVER;
// true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/depthFunc)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/depthFunc)

## See also

- [WebGLRenderingContext.enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md)
