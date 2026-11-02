---
title: MDN — XRTransientInputHitTestResult
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3ca7b3766375420a76456ed56ebcb9c9c2f6b95ff90fdc986482e39b5a67d759
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
upstream_status:
- experimental
---

# MDN — XRTransientInputHitTestResult

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrtransientinputhittestresult/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrtransientinputhittestresult/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRTransientInputHitTestResult`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult)

The **`XRTransientInputHitTestResult`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) contains an array of results of a hit test for transient input, grouped by input source.

You can get an array of `XRHitTestResult` objects for a frame by calling [XRFrame.getHitTestResultsForTransientInput()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResultsForTransientInput).

## Instance properties

- [XRTransientInputHitTestResult.inputSource](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult/inputSource) *[read-only]* *[experimental]*
  - : Represents the [XRInputSource](Web-API-XRInputSource--1995d92932.md) that was used to compute the `results` array.
- [XRTransientInputHitTestResult.results](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult/results) *[read-only]* *[experimental]*
  - : Represents an array of [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md) objects containing the hit test results for the input source, ordered by the distance along the ray used to perform the hit test, with the closest result at position 0.

## Instance methods

None.

## Examples

### Accessing transient input hit test results

Two arrays are used to access transient input hit test results. First, you get an array of `XRTransientInputHitTestResult` objects by calling [XRFrame.getHitTestResultsForTransientInput()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResultsForTransientInput). Second, to get to the actual [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md) objects for an input source, you dereference the `results` property on one of the `XRTransientInputHitTestResult` objects.

```js
// frame loop
function onXRFrame(time, xrFrame) {
  let hitTestResults = xrFrame.getHitTestResultsForTransientInput(
    transientHitTestSource,
  );

  hitTestResults.forEach((resultsPerInputSource) => {
    resultsPerInputSource.results.forEach((hitTest) => {
      // do something with the hit test
      hitTest.getPose(referenceSpace);
    });
  });
}
```

### Filtering input sources

The [inputSource](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult/inputSource) property allows you to filter hit test results by input source.

```js
// frame loop
function onXRFrame(time, xrFrame) {
  let hitTestResults = xrFrame.getHitTestResultsForTransientInput(
    transientHitTestSource,
  );

  hitTestResults.forEach((resultsPerInputSource) => {
    if (resultsPerInputSource.inputSource === myPreferredInputSource) {
      // act on hit test results from the preferred input source
    }
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestResult)

## See also

- [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md)
- [XRInputSource](Web-API-XRInputSource--1995d92932.md)
