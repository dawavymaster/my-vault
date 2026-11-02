---
title: 'MDN — XRPose: transform property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRPose/transform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6df3a167e1a849f9ba9c02aa36c2c9ac993856f65970f57f916517632e59ff6b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — XRPose: transform property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSource: handedness property](Web-API-XRInputSource-handedness--8c0cea5169.md) · [XRPose](Web-API-XRPose--a42b32179b.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/transform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrpose/transform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrpose/transform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRPose.transform`

## Reference text

*[secure context required]*

The `transform` read-only attribute of the
[XRPose](Web-API-XRPose--a42b32179b.md) interface is a [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object providing
the position and orientation of the pose relative to the base [XRSpace](Web-API-XRSpace--ea67420025.md)
as specified when the pose was obtained by calling
[XRFrame.getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose).

## Value

An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) which provides the position and orientation of the
[XRPose](Web-API-XRPose--a42b32179b.md) relative to the [XRFrame](Web-API-XRFrame--5189242084.md) to which this
`XRPose` is aligned. This is the same pose that's returned by the frame's
[getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose) method.

## Examples

This handler for the [XRSession](Web-API-XRSession--dbffcc4638.md) event [select](Web-API-XRSession-select_event--601893eda2.md) handles events for tracked pointers. It determines the targeted object by
passing the event frame's pose into a function called `findTargetUsingRay()`,
then dispatches the event differently depending on the user's handedness; this is done
by comparing the value of the [XRInputSource](Web-API-XRInputSource--1995d92932.md) property
[handedness](Web-API-XRInputSource-handedness--8c0cea5169.md) to a value in the variable
`user.handedness`. If the source is a controller in the user's primary hand,
a function is called on the targeted object called `primaryAction()`;
otherwise, it calls the targeted object's `offHandAction()` function.

```js
xrSession.addEventListener("select", (event) => {
  let source = event.inputSource;
  let frame = event.frame;
  let targetRayPose = frame.getPose(source.targetRaySpace, myRefSpace);
  let targetObject = findTargetUsingRay(targetRay.transform.matrix);

  if (source.targetRayMode === "tracked-pointer") {
    if (source.handedness === user.handedness) {
      targetObject.primaryAction();
    } else {
      targetObject.offHandAction();
    }
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/transform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/transform)
