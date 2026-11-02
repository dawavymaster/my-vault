---
title: MDN — XRHitTestResult
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c0254cc72f0c571b2df6b9c63b272a84c554db5a3fe71757c9e3d6629b7684f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
upstream_status:
- experimental
---

# MDN — XRHitTestResult

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRPose](Web-API-XRPose--a42b32179b.md) · [XRSession: requestHitTestSource() method](Web-API-XRSession-requestHitTestSource--13c860aae1.md) · [XRSession: requestReferenceSpace() method](Web-API-XRSession-requestReferenceSpace--01c48146dd.md) · [XRTransientInputHitTestResult](Web-API-XRTransientInputHitTestResult--35962651ae.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrhittestresult/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrhittestresult/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRHitTestResult`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult)

The **`XRHitTestResult`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) contains a single result of a hit test. You can get an array of `XRHitTestResult` objects for a frame by calling [XRFrame.getHitTestResults()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResults).

## Instance properties

None.

## Instance methods

- [XRHitTestResult.createAnchor()](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult/createAnchor) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRAnchor](https://developer.mozilla.org/en-US/docs/Web/API/XRAnchor) created from the hit test result.
- [XRHitTestResult.getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult/getPose) *[experimental]*
  - : Returns the [XRPose](Web-API-XRPose--a42b32179b.md) of the hit test result relative to the given base space.

## Examples

### Getting `XRHitTestResult` objects within the frame loop

In addition to showing `XRHitTestResult` within a frame loop, this example demonstrates a few things you must do before requesting this object. While setting up the session, specify `"hit-test"` as one of the `requiredFeatures`. Next, call [XRSession.requestHitTestSource()](Web-API-XRSession-requestHitTestSource--13c860aae1.md) with the desired references. (Obtain this by calling [XRSession.requestReferenceSpace()](Web-API-XRSession-requestReferenceSpace--01c48146dd.md).) This returns a [XRHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestSource). That you will use in the frame loop to get `XRHitTestResult` objects.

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

// frame loop
function onXRFrame(time, xrFrame) {
  let hitTestResults = xrFrame.getHitTestResults(hitTestSource);

  // do things with the hit test results
}
```

### Getting the hit test result's pose

Use [getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult/getPose) to query the result's pose.

```js
let hitTestResults = xrFrame.getHitTestResults(hitTestSource);

if (hitTestResults.length > 0) {
  let pose = hitTestResults[0].getPose(referenceSpace);
}
```

### Creating an anchor from a hit test result

Once you find intersections on real-world surfaces using hit testing, you can create an [XRAnchor](https://developer.mozilla.org/en-US/docs/Web/API/XRAnchor) to attach a virtual object to that location.

```js
hitTestResult.createAnchor().then(
  (anchor) => {
    // add anchored objects to the scene
  },
  (error) => {
    console.error(`Could not create anchor: ${error}`);
  },
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestResult)

## See also

- [XRTransientInputHitTestResult](Web-API-XRTransientInputHitTestResult--35962651ae.md)
- [XRPose](Web-API-XRPose--a42b32179b.md)
- [XRAnchor](https://developer.mozilla.org/en-US/docs/Web/API/XRAnchor)
