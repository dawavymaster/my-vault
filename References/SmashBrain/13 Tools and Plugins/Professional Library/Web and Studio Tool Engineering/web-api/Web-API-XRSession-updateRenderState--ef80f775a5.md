---
title: 'MDN — XRSession: updateRenderState() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/updateRenderState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f79526a6c56a92195c88cd5c56b0cb5410fbd176d222870cb92b3d1246a932a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 513
upstream_status:
- experimental
---

# MDN — XRSession: updateRenderState() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) · [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/updateRenderState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/updaterenderstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/updaterenderstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRSession.updateRenderState`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/updateRenderState)*[secure context required]*

The `updateRenderState()` method of the [XRSession](Web-API-XRSession--dbffcc4638.md) interface of the [WebXR API](Web-API-WebXR_Device_API--c6e2cceb99.md) schedules changes to be applied to the active render state ([XRRenderState](Web-API-XRRenderState--dd3c01e396.md)) prior to rendering of the next frame.

## Syntax

```js-nolint
updateRenderState()
updateRenderState(state)
```

### Parameters

- `state` *[optional]*
  - : An optional object to configure the [XRRenderState](Web-API-XRRenderState--dd3c01e396.md). If none is provided, a default configuration will be used.
    - `baseLayer` *[optional]*: An [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) object from which the WebXR compositor will obtain imagery. This is `null` by default. To specify other (or multiple) layers, see the `layers` option.
    - `depthFar` *[optional]*: A floating-point value specifying the distance in meters from the viewer to the far clip plane, which is a plane parallel to the display surface beyond which no further rendering will occur. All rendering will take place between the distances specified by `depthNear` and `depthFar`. This is 1000 meters (1 kilometer) by default.
    - `depthNear` *[optional]*: A floating-point value indicating the distance in meters from the viewer to a plane parallel to the display surface to be the **near clip plane**. No part of the scene on the viewer's side of this plane will be rendered. This is 0.1 meters (10 centimeters) by default.
    - `inlineVerticalFieldOfView` *[optional]*: A floating-point value indicating the default field of view, in radians, to be used when computing the projection matrix for an `inline` [XRSession](Web-API-XRSession--dbffcc4638.md). The projection matrix calculation also takes into account the output canvas's [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio). This property _must not_ be specified for immersive sessions, so the value is `null` by default for immersive sessions. The default value is otherwise π \* 0.5 (half of the value of pi).
    - `layers` *[optional]*: An ordered array of [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer) objects specifying the layers that should be presented to the XR device. Setting `layers` will override the `baseLayer` if one is present, with `baseLayer` reporting `null`. The order of the layers given is "back-to-front". For alpha blending of layers, see the [XRCompositionLayer.blendTextureSourceAlpha](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/blendTextureSourceAlpha) property.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in any of the following situations:
    - The [XRSession](Web-API-XRSession--dbffcc4638.md) has already ended, so you cannot change its render state.
    - The `baseLayer` was created by an `XRSession` other than the one on which `updateRenderState()` was called.
    - The `inlineVerticalFieldOfView` option was set, but the session is immersive, and therefore, does not allow this property to be used.

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in any of the following situations:
    - The `layers` option is used in a session that has been created without the `layers` feature.
    - Both the `baseLayer` and `layers` options are specified.

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `layers` option contains duplicate instances.

## Examples

### Adding a `baseLayer`

This example creates a WebGL context that is compatible with an immersive XR device and then uses it to create an [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md). The method `updateRenderState()` is then called to associate the new `XRWebGLLayer`.

```js
function onXRSessionStarted(xrSession) {
  let glCanvas = document.createElement("canvas");
  let gl = glCanvas.getContext("webgl", { xrCompatible: true });

  loadWebGLResources();

  xrSession.updateRenderState({
    baseLayer: new XRWebGLLayer(xrSession, gl),
  });
}
```

### Setting the `layers` array

To use WebXR layers, the XR session needs to be created with the `layers` feature descriptor (see [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md)). You can then create various WebXR layers such as

- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md)
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md)
- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)

Other layers, such as [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md) or [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) are also available.

Layers will be presented in the order they are given in the `layers` array, with layers being given in "back-to-front" order.

```js
const xrSession = navigator.xr.requestSession("immersive-ar", {
  optionalFeatures: ["layers"],
});

function onXRSessionStarted(xrSession) {
  const glCanvas = document.createElement("canvas");
  const gl = glCanvas.getContext("webgl", { xrCompatible: true });
  const xrGlBinding = new XRWebGLBinding(xrSession, gl);
  const projectionLayer = new XRWebGLLayer(xrSession, gl);
  const quadLayer = xrGlBinding.createQuadLayer({
    pixelWidth: 1024,
    pixelHeight: 1024,
  });

  xrSession.updateRenderState({
    layers: [projectionLayer, quadLayer],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/updateRenderState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/updateRenderState)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [XRRenderState](Web-API-XRRenderState--dd3c01e396.md)
- [XRSession.renderState](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/renderState)
