---
title: 'MDN — XRWebGLLayer: ignoreDepthValues property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/ignoreDepthValues
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: be860774276a65935745f93e3eac31f7b5d8501a0f3866d74c9b74ec4122ad46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 365
upstream_status:
- experimental
---

# MDN — XRWebGLLayer: ignoreDepthValues property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: depthFunc() method](Web-API-WebGLRenderingContext-depthFunc--ab88ad6ef1.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Fundamentals of WebXR](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) · [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) · [XRWebGLLayer: XRWebGLLayer() constructor](Web-API-XRWebGLLayer-XRWebGLLayer--4fd8eea1db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/ignoreDepthValues) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/ignoredepthvalues/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/ignoredepthvalues/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRWebGLLayer.ignoreDepthValues`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/ignoreDepthValues)*[secure context required]*

The read-only [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) property
**`ignoreDepthValues`** is a Boolean value which is
`true` if the session has been configured to ignore the values in the depth
buffer while rendering the scene. If the depth buffer is being used to determine the
position of vertices, this property is `false`.

The value of `ignoreDepthValues` can only be set when the
[XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) is instantiated, by setting the corresponding value in the [constructor's](Web-API-XRWebGLLayer-XRWebGLLayer--4fd8eea1db.md) `options` parameter.

## Value

A Boolean value which is `true` if the WebGL context's depth buffer is being
used while computing the locations of points in the 3D world. Otherwise, if this is
`true`, the depth buffer's values are being used to assist in placing objects
in the scene. Since the [XR compositor](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) uses the depth buffer by default, this value is `false`
unless explicitly set otherwise when creating the [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) using its
constructor, [XRWebGLLayer()](Web-API-XRWebGLLayer-XRWebGLLayer--4fd8eea1db.md).

## Usage notes

When the `ignoreDepthValues` property is `false`, the XR
compositor uses the values found in the depth buffer, which should be accurate for the
scene, in order to potentially improve the quality or the output as well as the comfort
level for the viewer.

The depth buffer is [framebufferWidth](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebufferWidth)
entries wide and [framebuffer](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebufferHeight) entries
tall. Each entry in the buffer specifies the depth at which the corresponding pixel is
located, and has a value between 0.0 and 1.0.

A depth buffer pixel value of 0.0 corresponds to the depth given by the session's
[depthNear](https://developer.mozilla.org/en-US/docs/Web/API/XRRenderState/depthNear) and a value of 1.0 corresponds to
the depth given by [depthFar](https://developer.mozilla.org/en-US/docs/Web/API/XRRenderState/depthFar).

The depth, in tandem with the coordinates of each point being rendered, makes it
possible to more accurately represent the scene in the 3D space.

## Examples

If the Web application which is using WeXR is rendering its content without using a
depth buffer—or if the depth buffer's contents are invalid—you should disable the use of
the depth buffer for WebXR rendering by setting `ignoreDepthValues` to true
when creating the [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md). This is demonstrated in the snippet of
code below:

```js
const glLayerOptions = {
  ignoreDepthValues: true,
};

let glLayer = new XRWebGLLayer(xrSession, gl, glLayerOptions);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/ignoreDepthValues)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/ignoreDepthValues)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- WebGL depth buffer related methods: [depthFunc()](Web-API-WebGLRenderingContext-depthFunc--ab88ad6ef1.md), [clearDepth()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clearDepth)
