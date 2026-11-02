---
title: 'MDN — XRFrame: getViewerPose() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getViewerPose
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a61bf891c049857803fa2881d1c4e9d7bdd4e0333d4c2930f8f9e6a2601f3666
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
upstream_status:
- experimental
---

# MDN — XRFrame: getViewerPose() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Movement, orientation, and motion: A WebXR example](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) · [XRSession: requestAnimationFrame() method](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) · [XRViewerPose](Web-API-XRViewerPose--271fc75230.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getViewerPose) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrframe/getviewerpose/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrframe/getviewerpose/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRFrame.getViewerPose`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getViewerPose)*[secure context required]*

The **`getViewerPose()`** method, a member of the [XRFrame](Web-API-XRFrame--5189242084.md) interface, returns a [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) object which describes the viewer's pose (position and orientation) relative to the specified reference space.

See the [getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose) method for a way to calculate a pose that represents the difference between two spaces.

## Syntax

```js-nolint
getViewerPose(referenceSpace)
```

### Parameters

- `referenceSpace`
  - : An [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) object specifying the space to use as the
    reference point or base for the computation of the viewer's current pose.

### Return value

A [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) describing the viewer's position and orientation relative
to the specified reference space.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `getViewerPose()` was not
    called within the context of a callback to a
    session's [XRSession.requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md).

## Examples

In this callback function for [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md), the [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) describing the viewer's viewpoint on the world is obtained by calling `getViewerPose()` on the [XRFrame](Web-API-XRFrame--5189242084.md) passed into the callback.

```js
viewerPose = xrFrame.getViewerPose(xrReferenceSpace);

if (viewerPose) {
  /* render the pose's views */
}
```

To see a complete example, take a look at [Movement, orientation, and motion](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getViewerPose)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getViewerPose)
