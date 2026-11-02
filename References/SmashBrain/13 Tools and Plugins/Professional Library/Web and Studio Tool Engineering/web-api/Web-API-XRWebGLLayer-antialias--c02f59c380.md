---
title: 'MDN — XRWebGLLayer: antialias property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/antialias
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 729582aaa7efbfbcb601258f762042d360218523a3b2fca32592c18f50ef40ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
upstream_status:
- experimental
---

# MDN — XRWebGLLayer: antialias property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Fundamentals of WebXR](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) · [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) · [XRWebGLLayer: XRWebGLLayer() constructor](Web-API-XRWebGLLayer-XRWebGLLayer--4fd8eea1db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/antialias) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/antialias/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/antialias/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRWebGLLayer.antialias`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/antialias)*[secure context required]*

The read-only [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) property
**`antialias`** is a Boolean value which is `true`
if the rendering layer's frame buffer supports anti-aliasing. Otherwise, this
property's value is `false`. The specific anti-aliasing technique used is left
to the [user agent's](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) discretion and cannot be specified by
the website or web app.

## Value

A Boolean value which is `true` if the WebGL rendering layer's frame buffer
is configured to support anti-aliasing. Otherwise, this property is `false`.

When the [WebXR compositor](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) is enabled, this value corresponds to the value of the
`antialias` property on the object returned by the WebGL context's
[getContentAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getContextAttributes)
method.

## Usage notes

Since this is a read-only property, you can set the anti-aliasing mode only when
initially creating the `XRWebGLLayer`, by specifying the `antialias`
property in the [XRWebGLLayer()](Web-API-XRWebGLLayer-XRWebGLLayer--4fd8eea1db.md)
constructor's `options` configuration object.

## Examples

This snippet checks the value of `antialias` to see if it should perform
additional work to attempt to compensate for the lack of anti-aliasing on the WebGL
layer.

```js
let glLayer = xrSession.renderState.baseLayer;
gl.bindFrameBuffer(gl.FRAMEBUFFER, glLayer.framebuffer);

/* .. */

if (!glLayer.antialias) {
  /* compensate for lack of anti-aliasing */
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/antialias)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/antialias)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
