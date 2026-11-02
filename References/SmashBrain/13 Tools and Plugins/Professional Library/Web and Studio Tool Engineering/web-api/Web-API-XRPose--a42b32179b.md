---
title: MDN — XRPose
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRPose
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 228118a8a22b537b8e95b3ec19637da1fa622bdf455447e7b66a00c4b7b57f14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 353
---

# MDN — XRPose

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Movement, orientation, and motion: A WebXR example](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) · [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) · [XRFrame: getViewerPose() method](Web-API-XRFrame-getViewerPose--df6a05107d.md) · [XRPose: emulatedPosition property](Web-API-XRPose-emulatedPosition--1834ac9bea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRPose) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrpose/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrpose/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRPose`

## Reference text

*[secure context required]*

`XRPose` is a [WebXR API](Web-API-WebXR_Device_API--c6e2cceb99.md) interface representing a position and orientation in the 3D space, relative to the [XRSpace](Web-API-XRSpace--ea67420025.md) within which it resides. The `XRSpace`—which is either an [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) or an [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md)—defines the coordinate system used for the pose and, in the case of an [XRViewerPose](Web-API-XRViewerPose--271fc75230.md), its underlying views.

To obtain the `XRPose` for the `XRSpace` used as the local coordinate system of an object, call [XRFrame.getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose), specifying that local `XRSpace` and the space to which you wish to convert:

```js
thePose = xrFrame.getPose(localSpace, baseSpace);
```

The pose for a viewer (or camera) is represented by the [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) subclass of `XRPose`. This is obtained using [XRFrame.getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) instead of `getPose()`, specifying a reference space which has been adjusted to position and orient the node to provide the desired viewing position and angle:

```js
viewerPose = xrFrame.getViewerPose(adjReferenceSpace);
```

Here, `adjReferenceSpace` is a reference space which has been updated using the base frame of reference for the frame and any adjustments needed to position the viewer based on movement or rotation which is being supplied from a source other than the XR device, such as keyboard or mouse inputs.

See the article [Movement, orientation, and motion](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) for further details and an example with thorough explanations of what's going on.

## Instance properties

- [XRPose.angularVelocity](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/angularVelocity) *[read-only]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) describing the angular velocity in radians per second relative to the base [XRSpace](Web-API-XRSpace--ea67420025.md).
- [XRPose.emulatedPosition](Web-API-XRPose-emulatedPosition--1834ac9bea.md) *[read-only]*
  - : A Boolean value which is `false` if the position and orientation given by [transform](Web-API-XRPose-transform--9600a2d4b6.md) is obtained directly from a full six degree of freedom (6DoF) XR device (that is, a device which tracks not only the pitch, yaw, and roll of the head but also the forward, backward, and side-to-side motion of the viewer). If any component of the `transform` is computed or created artificially (such as by using mouse or keyboard controls to move through space), this value is instead `true`, indicating that the `transform` is in part emulated in software.
- [XRPose.linearVelocity](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/linearVelocity) *[read-only]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) describing the linear velocity in meters per second relative to the base [XRSpace](Web-API-XRSpace--ea67420025.md).
- [XRPose.transform](Web-API-XRPose-transform--9600a2d4b6.md) *[read-only]*
  - : A [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) which provides the position and orientation of the pose relative to the base [XRSpace](Web-API-XRSpace--ea67420025.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRPose)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRPose)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [XRFrame.getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose)
- [XRViewerPose](Web-API-XRViewerPose--271fc75230.md)
