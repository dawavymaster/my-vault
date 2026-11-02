---
title: MDN — XRRay
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRRay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 686d837a50fa8fb080b0dda06f38fcdf7ee18873620817382b6ab8a0cb6a1ebe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
upstream_status:
- experimental
---

# MDN — XRRay

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md) · [XRRay: XRRay() constructor](Web-API-XRRay-XRRay--31adf162e1.md) · [XRSession: requestHitTestSource() method](Web-API-XRSession-requestHitTestSource--13c860aae1.md) · [XRSession: requestHitTestSourceForTransientInput() method](Web-API-XRSession-requestHitTestSourceForTransientInput--2fdcab1bdd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRRay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrray/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrray/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRRay`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRRay)

The **`XRRay`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is a geometric ray described by an origin point and a direction vector.

`XRRay` objects can be passed to [XRSession.requestHitTestSource()](Web-API-XRSession-requestHitTestSource--13c860aae1.md) or [XRSession.requestHitTestSourceForTransientInput()](Web-API-XRSession-requestHitTestSourceForTransientInput--2fdcab1bdd.md) to perform hit testing.

## Constructor

- [XRRay()](Web-API-XRRay-XRRay--31adf162e1.md) *[experimental]*
  - : Creates a new `XRRay` object.

## Instance properties

- [XRRay.direction](https://developer.mozilla.org/en-US/docs/Web/API/XRRay/direction) *[read-only]* *[experimental]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) representing the ray's 3-dimensional directional vector.
- [XRRay.matrix](https://developer.mozilla.org/en-US/docs/Web/API/XRRay/matrix) *[read-only]* *[experimental]*
  - : A transform that can be used to position objects along the `XRRay`. This is a 4 by 4 matrix given as a 16 element [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) in column major order.
- [XRRay.origin](https://developer.mozilla.org/en-US/docs/Web/API/XRRay/origin) *[read-only]* *[experimental]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) representing the 3-dimensional point in space that the ray originates from, in meters.

## Instance methods

None.

## Examples

### Using `XRRay` to request a hit test source

The [XRSession.requestHitTestSource()](Web-API-XRSession-requestHitTestSource--13c860aae1.md) method takes an `XRRay` object for its `offsetRay` option. In this example, the hit test source is positioned slightly above the viewer as the application has some UI elements at the bottom while wanting to maintain the perception of a centered cursor.

```js
const xrSession = navigator.xr.requestSession("immersive-ar", {
  requiredFeatures: ["local", "hit-test"],
});

let hitTestSource = null;

xrSession
  .requestHitTestSource({
    space: viewerSpace, // obtained from xrSession.requestReferenceSpace("viewer");
    offsetRay: new XRRay({ y: 0.5 }),
  })
  .then((viewerHitTestSource) => {
    hitTestSource = viewerHitTestSource;
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRay)

## See also

- [XRSession.requestHitTestSource()](Web-API-XRSession-requestHitTestSource--13c860aae1.md)
- [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md)
