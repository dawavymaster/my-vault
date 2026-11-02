---
title: 'MDN — WebGL2RenderingContext: clientWaitSync() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/clientWaitSync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ce7c1987ad9ec797e11ea55ab6f1d4c23f7c8b466ee390fefe9df2b60964eef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — WebGL2RenderingContext: clientWaitSync() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/clientWaitSync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/clientwaitsync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/clientwaitsync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.clientWaitSync`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.clientWaitSync()`** method of the
[WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) blocks and waits for a
[WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object to become signaled or a given timeout to be passed.

## Syntax

```js-nolint
clientWaitSync(sync, flags, timeout)
```

### Parameters

- `sync`
  - : A [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object on which to wait on.
- `flags`
  - : A [GLbitfield](Web-API-WebGL_API-Types--fcae344f99.md) specifying a bitwise combination of flags controlling
    the flushing behavior. May be `gl.SYNC_FLUSH_COMMANDS_BIT`.
- `timeout`
  - : A [GLint64](Web-API-WebGL_API-Types--fcae344f99.md) specifying a timeout (in nanoseconds) for which to wait for
    the sync object to become signaled. Must not be larger than
    `gl.MAX_CLIENT_WAIT_TIMEOUT_WEBGL`.

### Return value

A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the sync object's status.

- `gl.ALREADY_SIGNALED`: Indicates that the sync object was signaled when
  this method was called.
- `gl.TIMEOUT_EXPIRED`: Indicates that the `timeout` time passed
  and that the sync object did not become signaled.
- `gl.CONDITION_SATISFIED`: Indicates that the sync object was signaled
  before the `timeout` expired.
- `gl.WAIT_FAILED`: Indicates that an error occurred during the execution.

## Examples

```js
const sync = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0);
const status = gl.clientWaitSync(sync, 0, 0);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/clientWaitSync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/clientWaitSync)

## See also

- [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync)
