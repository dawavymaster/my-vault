---
title: 'MDN — XRInputSourceEvent: frame property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent/frame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00b189a35a1dcd98e6cae42ab244ad4049dd573e9ef865762dad7b62d2f8a0f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — XRInputSourceEvent: frame property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Rendering and the WebXR frame animation callback](Web-API-WebXR_Device_API-Rendering--1b039b660a.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRFrame: getViewerPose() method](Web-API-XRFrame-getViewerPose--df6a05107d.md) · [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) · [XRSession: selectstart event](Web-API-XRSession-selectstart_event--ea90295e16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent/frame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceevent/frame/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceevent/frame/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRInputSourceEvent.frame`

## Reference text

*[secure context required]*

The read-only [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) property
**`frame`** specifies an [XRFrame](Web-API-XRFrame--5189242084.md) object
representing the event frame during which a [WebXR](Web-API-WebXR_Device_API--c6e2cceb99.md) user input occurred.
This may thus be an event which occurred in the past rather than a current or impending
event.

## Value

An [XRFrame](Web-API-XRFrame--5189242084.md) indicating the event frame at which the user input event
described by the object took place.

## Usage notes

The event frame does not correspond to a visual frame as is delivered to the frame
rendering callback function (see [Rendering and the WebXR frame rendering callback](Web-API-WebXR_Device_API-Rendering--1b039b660a.md) for details on the callback). Instead, the `XRFrame`
specified by the `frame` property is a method to provide access to the
[getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose) method, which you can use to get the
relative positions of the objects in the scene at the time the event occurred.

However, since the event frame isn't an animation frame, there is no viewer pose
available to represent the viewer's current point of view; the results of calling
[getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) will be an
[XRViewerPose](Web-API-XRViewerPose--271fc75230.md) with an empty [views](Web-API-XRViewerPose-views--53b9958a27.md)
list.

## Examples

This code shows a handler for the [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md) event which gets the target ray's pose from the frame, mapping the pose
representing the ray (`event.inputSource.targetRaySpace`) to the overall
reference space `myRefSpace`.

Then, if the result isn't `null`, the target ray pose's transform is passed
into a function called `myCheckAndHandleHit()` to see if the ray was pointing
at anything when the select was triggered.

```js
xrSession.onselectstart = (event) => {
  let targetRayPose = event.frame.getPose(
    event.inputSource.targetRaySpace,
    myRefSpace,
  );
  if (targetRayPose) {
    checkAndHandleHit(targetRayPose.transform);
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent/frame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent/frame)
