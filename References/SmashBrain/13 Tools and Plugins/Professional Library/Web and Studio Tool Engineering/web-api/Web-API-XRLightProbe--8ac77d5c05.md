---
title: MDN — XRLightProbe
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe6c8dcb2ec863984add695288d12aa4894e2b298735f5dd30e22e3b56831ce0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
upstream_status:
- experimental
---

# MDN — XRLightProbe

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRSession: requestLightProbe() method](Web-API-XRSession-requestLightProbe--dec5ed62bc.md) · [XRSpace](Web-API-XRSpace--ea67420025.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrlightprobe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrlightprobe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRLightProbe`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe)

The **`XRLightProbe`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) contains lighting information at a given point in the user's environment. You can get an `XRLighting` object using the [XRSession.requestLightProbe()](Web-API-XRSession-requestLightProbe--dec5ed62bc.md) method.

This object doesn't itself contain lighting values, but it is used to collect lighting states for each [XRFrame](Web-API-XRFrame--5189242084.md). See [XRLightEstimate](https://developer.mozilla.org/en-US/docs/Web/API/XRLightEstimate) for the estimated lighting values for an `XRLightProbe`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe)

## Instance properties

- `XRLightProbe.onreflectionchange`
  - : Event handler property for the [reflectionchange](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe/reflectionchange_event) event.
- [XRLightProbe.probeSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe/probeSpace) *[read-only]* *[experimental]*
  - : An [XRSpace](Web-API-XRSpace--ea67420025.md) tracking the position and orientation the lighting estimations are relative to.

## Instance methods

None.

## Events

- [reflectionchange](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe/reflectionchange_event) *[experimental]*
  - : Fired each time the estimated reflection cube map changes. (This happens when the user moves around and the environment's lighting changes.)

## Examples

### Getting an `XRLightProbe` object for a session

Use the [XRSession.requestLightProbe()](Web-API-XRSession-requestLightProbe--dec5ed62bc.md) method to get a light probe.

```js
const lightProbe = await xrSession.requestLightProbe();
```

### Getting a probe pose within an `XRFrame`

Pass the light probe's `probeSpace` to [XRFrame.getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose) to get a light probe for a pose.

```js
const probePose = xrFrame.getPose(lightProbe.probeSpace, xrReferenceSpace);
```

### Using the `reflectionchange` event

Pass `XRLightProbe` to get a reflection cube map whenever the [reflectionchange](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe/reflectionchange_event) event fires. See also [XRWebGLBinding.getReflectionCubeMap()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getReflectionCubeMap).

```js
const glBinding = new XRWebGLBinding(xrSession, gl);
const lightProbe = await xrSession.requestLightProbe();
let glCubeMap = glBinding.getReflectionCubeMap(lightProbe);

lightProbe.addEventListener("reflectionchange", () => {
  glCubeMap = glBinding.getReflectionCubeMap(lightProbe);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRLightProbe)

## See also

- [XRSession.requestLightProbe()](Web-API-XRSession-requestLightProbe--dec5ed62bc.md)
