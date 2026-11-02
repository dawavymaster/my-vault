---
title: 'MDN — WebGLRenderingContext: isContextLost() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isContextLost
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eb778490ac5151c2e55339015a17f626f9333225b772be2af9dfcfa12449f453
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — WebGLRenderingContext: isContextLost() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isContextLost) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/iscontextlost/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/iscontextlost/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.isContextLost`

## Reference text

*[worker availability: see upstream page]*

The
**`WebGLRenderingContext.isContextLost()`** method returns a
boolean value indicating whether or not the WebGL context has been lost and
must be re-established before rendering can resume.

## Syntax

```js-nolint
isContextLost()
```

### Parameters

None.

### Return value

A boolean value which is `true` if the context is lost, or
`false` if not.

## Usage notes

There are several reasons why a WebGL context may be lost, making it necessary to
re-establish the context before resuming rendering. Examples include:

- Two or more pages are using the GPU, but together place too high a demand on the
  GPU, so the browser tells the two contexts that they've lost the connection, then
  selects one of the two to restore access for.
- The user's computer has multiple graphics processors (such as a laptop with both
  mobile and desktop class GPUs, the former used primarily when on battery power), and
  the user or system decides to switch GPUs. In this case, all contexts are lost, then
  restored after switching GPUs.
- Another page running in the user's browser performs an operation using the GPU that
  takes too long, causing the browser to decide to reset the GPU in order to break the
  stall. This would cause every WebGL context to be lost throughout the entire browser.
- The user updates their graphics driver on an operating system that allows graphics
  drivers to be updated without restarting the system.

## Examples

For example, when checking for program linking success, you could also check if the
context is not lost:

```js
gl.linkProgram(program);

if (!gl.getProgramParameter(program, gl.LINK_STATUS) && !gl.isContextLost()) {
  const info = gl.getProgramInfoLog(program);
  console.log(`Error linking program:\n${info}`);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isContextLost)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isContextLost)

## See also

- The [WebGLContextEvent](https://developer.mozilla.org/en-US/docs/Web/API/WebGLContextEvent) signals changes in the context state.
- [Handling lost context in WebGL](https://wikis.khronos.org/webgl/HandlingContextLost): Khronos WebGL wiki
