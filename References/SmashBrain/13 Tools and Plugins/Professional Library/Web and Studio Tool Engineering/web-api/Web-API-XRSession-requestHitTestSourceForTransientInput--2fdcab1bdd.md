---
title: 'MDN — XRSession: requestHitTestSourceForTransientInput() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSourceForTransientInput
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c01f54602e773d222be3f20fce974a731ba7bb49f6a636372dfdeb6ce558e5fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
upstream_status:
- experimental
---

# MDN — XRSession: requestHitTestSourceForTransientInput() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRRay](Web-API-XRRay--125c01a004.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSession: requestHitTestSource() method](Web-API-XRSession-requestHitTestSource--13c860aae1.md) · [XRSystem: requestSession() method](Web-API-XRSystem-requestSession--c25747df65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSourceForTransientInput) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requesthittestsourcefortransientinput/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requesthittestsourcefortransientinput/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRSession.requestHitTestSourceForTransientInput`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSourceForTransientInput)*[secure context required]*

The **`requestHitTestSourceForTransientInput()`** method of the
[XRSession](Web-API-XRSession--dbffcc4638.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRTransientInputHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestSource) object that can be passed to [XRFrame.getHitTestResultsForTransientInput()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResultsForTransientInput).

## Syntax

```js-nolint
requestHitTestSourceForTransientInput(options)
```

### Parameters

- `options`
  - : An object containing configuration options, specifically:
    - `profile`
      - : A string specifying the [input profile name](Web-API-XRInputSource--1995d92932.md) of the transient input source that will be used to compute hit test results.
    - `entityTypes` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) specifying the types of entities to be used for hit test source creation. If no entity type is specified, the array defaults to a single element with the `plane` type. Possible types:
        - `point`: Compute hit test results based on characteristic points detected.
        - `plane`: Compute hit test results based on real-world planes detected.
        - `mesh`: Compute hit test results based on meshes detected.
    - `offsetRay` *[optional]*
      - : The [XRRay](Web-API-XRRay--125c01a004.md) object that will be used to perform hit test. If no `XRRay` object has been provided, a new `XRRay` object is constructed without any parameters.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRTransientInputHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestSource) object.

### Exceptions

Rather than throwing true exceptions, `requestHitTestSourceForTransientInput()` rejects the
returned promise with a [DOMException](Web-API-DOMException--e2b088cb9e.md), specifically, one of the following:

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `hit-test` is not an enabled feature in [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the session has already ended.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if there is an unreasonable number of requests. Some user agents might limit usage for privacy reasons.

## Examples

### Requesting a transient hit test source

To request a hit test source, start an [XRSession](Web-API-XRSession--dbffcc4638.md) with the `hit-test` session feature enabled. Next, configure the hit test source and store it for later use in the frame loop and call [XRFrame.getHitTestResultsForTransientInput()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResultsForTransientInput) to obtain the result.

```js
const xrSession = navigator.xr.requestSession("immersive-ar", {
  requiredFeatures: ["local", "hit-test"],
});

let transientHitTestSource = null;

xrSession
  .requestHitTestSourceForTransientInput({
    profile: "generic-touchscreen",
    offsetRay: new XRRay(),
  })
  .then((touchScreenHitTestSource) => {
    transientHitTestSource = touchScreenHitTestSource;
  });

// frame loop
function onXRFrame(time, xrFrame) {
  let hitTestResults = xrFrame.getHitTestResultsForTransientInput(
    transientHitTestSource,
  );

  // do things with the transient hit test results
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSourceForTransientInput)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestHitTestSourceForTransientInput)

## See also

- [XRSession.requestHitTestSource()](Web-API-XRSession-requestHitTestSource--13c860aae1.md)
