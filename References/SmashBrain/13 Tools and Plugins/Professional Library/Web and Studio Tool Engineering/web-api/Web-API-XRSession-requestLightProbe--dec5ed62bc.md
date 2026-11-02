---
title: 'MDN — XRSession: requestLightProbe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestLightProbe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 381df5fc22fb1b5024b4d3805acb64b72d66f21350e534bb3f18a138a8d7c708
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
upstream_status:
- experimental
---

# MDN — XRSession: requestLightProbe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [XRLightProbe](Web-API-XRLightProbe--8ac77d5c05.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSystem: requestSession() method](Web-API-XRSystem-requestSession--c25747df65.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestLightProbe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requestlightprobe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requestlightprobe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRSession.requestLightProbe`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestLightProbe)*[secure context required]*

The **`requestLightProbe()`** method of the
[XRSession](Web-API-XRSession--dbffcc4638.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRLightProbe](Web-API-XRLightProbe--8ac77d5c05.md) object that estimates lighting information at a given point in the user's environment.

## Syntax

```js-nolint
requestLightProbe()
requestLightProbe(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing configuration options, specifically:
    - `reflectionFormat`
      - : The internal reflection format indicating how the texture data is represented, either `srgba8` (default value) or `rgba16f`. See also [XRSession.preferredReflectionFormat](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/preferredReflectionFormat).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRLightProbe](Web-API-XRLightProbe--8ac77d5c05.md) object.

### Exceptions

Rather than throwing true exceptions, `requestLightProbe()` rejects the
returned promise with a [DOMException](Web-API-DOMException--e2b088cb9e.md), specifically, one of the following:

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `lighting-estimation` is not an enabled feature in [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md) or if the `reflectionFormat` is not `srgb8` or the `preferredReflectionFormat`.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the session has already ended.

## Examples

### Requesting a light probe with the system's preferred format

The default format is `srgb8`, however, some rendering engines may use other (high dynamic range) formats. You can request the light probe with [XRSession.preferredReflectionFormat](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/preferredReflectionFormat) which reports the preferred internal format.

```js
const lightProbe = await xrSession.requestLightProbe({
  reflectionFormat: xrSession.preferredReflectionFormat,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestLightProbe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestLightProbe)

## See also

- [XRSession.preferredReflectionFormat](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/preferredReflectionFormat)
