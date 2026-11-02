---
title: 'MDN — XRSession: requestReferenceSpace() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestReferenceSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4d94a4e14e7b60c83eb645f65c6eef246a395d4cda94041b8e2dd3a04e412a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 431
upstream_status:
- experimental
---

# MDN — XRSession: requestReferenceSpace() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) · [XRBoundedReferenceSpace: boundsGeometry property](Web-API-XRBoundedReferenceSpace-boundsGeometry--9f3717c165.md) · [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestReferenceSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requestreferencespace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requestreferencespace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRSession.requestReferenceSpace`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestReferenceSpace)*[secure context required]*

The **`requestReferenceSpace()`** method of the
[XRSession](Web-API-XRSession--dbffcc4638.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with
an instance of either [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md)
or [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) as appropriate given the type of reference
space requested.

## Syntax

```js-nolint
requestReferenceSpace(referenceSpaceType)
```

### Parameters

- `type`
  - : A string specifying the type of reference space for which an instance is to be returned.
    The string must be one of the values below.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) object.

The types of reference space are listed below, with brief information about their use cases and which interface is used to implement them.

- `bounded-floor`
  - : An [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) similar to the `local` type, except the user is not expected to move outside a predetermined boundary, given by the [boundsGeometry](Web-API-XRBoundedReferenceSpace-boundsGeometry--9f3717c165.md) in the returned object.
- `local`
  - : An [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) tracking space whose native origin is located near the viewer's position at the time the session was created. The exact position depends on the underlying platform and implementation. The user isn't expected to move much if at all beyond their starting position, and tracking is optimized for this use case. For devices with six degrees of freedom (6DoF) tracking, the `local` reference space tries to keep the origin stable relative to the environment.
- `local-floor`
  - : An [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) similar to the `local` type, except the starting position is placed in a safe location for the viewer to stand, where the value of the y axis is 0 at floor level. If that floor level isn't known, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) will estimate the floor level. If the estimated floor level is non-zero, the browser is expected to round it such a way as to avoid [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) (likely to the nearest centimeter).
- `unbounded`
  - : An [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) tracking space which allows the user total freedom of movement, possibly over extremely long distances from their origin point. The viewer isn't tracked at all; tracking is optimized for stability around the user's current position, so the native origin may drift as needed to accommodate that need.
- `viewer`
  - : An [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) tracking space whose native origin tracks the viewer's position and orientation. This is used for environments in which the user can physically move around, and is supported by all instances of [XRSession](Web-API-XRSession--dbffcc4638.md), both immersive and inline, though it's most useful for inline sessions. It's particularly useful when determining the distance between the viewer and an input, or when working with offset spaces. Otherwise, typically, one of the other reference space types will be used more often.

### Exceptions

Rather than throwing true exceptions, `requestReferenceSpace()` rejects the
returned promise with a [DOMException](Web-API-DOMException--e2b088cb9e.md) whose name is found in the list
below:

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The requested reference space is not supported.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestReferenceSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestReferenceSpace)
