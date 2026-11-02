---
title: 'MDN — XRSession: requestHitTestSource() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a684f79194bb0badfaade4d1043daddeee2a7fe9a92d778fc1a92df6b3a75d5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
upstream_status:
- experimental
---

# MDN — XRSession: requestHitTestSource() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [XRRay](Web-API-XRRay--125c01a004.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSession: requestHitTestSourceForTransientInput() method](Web-API-XRSession-requestHitTestSourceForTransientInput--2fdcab1bdd.md) · [XRSpace](Web-API-XRSpace--ea67420025.md) · [XRSystem: requestSession() method](Web-API-XRSystem-requestSession--c25747df65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requesthittestsource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requesthittestsource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRSession.requestHitTestSource`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSource)*[secure context required]*

The **`requestHitTestSource()`** method of the
[XRSession](Web-API-XRSession--dbffcc4638.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestSource) object that can be passed to [XRFrame.getHitTestResults()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResults).

## Syntax

```js-nolint
requestHitTestSource(options)
```

### Parameters

- `options`
  - : An object containing configuration options, specifically:
    - `space`
      - : The [XRSpace](Web-API-XRSpace--ea67420025.md) that will be tracked by the hit test source.
    - `entityTypes` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) specifying the types of entities to be used for hit test source creation. If no entity type is specified, the array defaults to a single element with the `plane` type. Possible types:
        - `point`: Compute hit test results based on characteristic points detected.
        - `plane`: Compute hit test results based on real-world planes detected.
        - `mesh`: Compute hit test results based on meshes detected.
    - `offsetRay` *[optional]*
      - : The [XRRay](Web-API-XRRay--125c01a004.md) object that will be used to perform hit test. If no `XRRay` object has been provided, a new `XRRay` object is constructed without any parameters.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestSource) object.

### Exceptions

Rather than throwing true exceptions, `requestHitTestSource()` rejects the
returned promise with a [DOMException](Web-API-DOMException--e2b088cb9e.md), specifically, one of the following:

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `hit-test` is not an enabled feature in [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the session has already ended.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if there is an unreasonable number of requests. Some user agents might limit usage for privacy reasons.

## Examples

### Requesting a hit test source

To request a hit test source, start an [XRSession](Web-API-XRSession--dbffcc4638.md) with the `hit-test` session feature enabled. Next, configure the hit test source and store it for later use in the frame loop and call [XRFrame.getHitTestResults()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResults) to obtain the result.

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSource)

## See also

- [XRSession.requestHitTestSourceForTransientInput()](Web-API-XRSession-requestHitTestSourceForTransientInput--2fdcab1bdd.md)
