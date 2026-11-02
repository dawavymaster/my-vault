---
title: MDN — XRRigidTransform
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ce45ebd0317b5722d3d44a88878e85ad4aaf16bd0e63b86f629a8a5643b0487
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — XRRigidTransform

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRPose](Web-API-XRPose--a42b32179b.md) · [XRPose: transform property](Web-API-XRPose-transform--9600a2d4b6.md) · [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) · [XRReferenceSpace: getOffsetReferenceSpace() method](Web-API-XRReferenceSpace-getOffsetReferenceSpace--2219e09b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrrigidtransform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrrigidtransform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRRigidTransform`

## Reference text

*[secure context required]*

The **`XRRigidTransform`** is a [WebXR API](Web-API-WebXR_Device_API--c6e2cceb99.md) interface that represents the 3D geometric transform described by a position and orientation.

`XRRigidTransform` is used to specify transforms throughout the WebXR APIs, including:

- The offset and orientation relative to the parent reference space to use when creating a new reference space with [getOffsetReferenceSpace()](Web-API-XRReferenceSpace-getOffsetReferenceSpace--2219e09b21.md).
- The [transform](Web-API-XRView-transform--35e32e16e1.md) of an [XRView](Web-API-XRView--69bbf910d9.md).
- The [transform](Web-API-XRPose-transform--9600a2d4b6.md) of an [XRPose](Web-API-XRPose--a42b32179b.md).
- The [XRReferenceSpaceEvent](Web-API-XRReferenceSpaceEvent--91287fefe9.md) event's [transform](Web-API-XRReferenceSpaceEvent-transform--f556b1e252.md) property, as found in the [reset](Web-API-XRReferenceSpace-reset_event--4673b7a3d8.md) event received by an [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md).

Using `XRRigidTransform` in these places rather than bare arrays that provide the matrix data has an advantage. It automatically computes the inverse of the transform and even caches it making subsequent requests significantly faster.

## Constructor

- [XRRigidTransform()](Web-API-XRRigidTransform-XRRigidTransform--cabb68ddd3.md)
  - : Creates a new `XRRigidTransform` object which represents a transform that applies a specified position and/or orientation.

## Instance properties

- [XRRigidTransform.position](Web-API-XRRigidTransform-position--237cf8621e.md) *[read-only]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) specifying a 3-dimensional point, expressed in meters, describing the translation component of the transform. The [w](https://developer.mozilla.org/en-US/docs/Web/API/DOMPointReadonly/w) property is always `1.0`.
- [XRRigidTransform.orientation](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform/orientation) *[read-only]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) which contains a unit quaternion describing the rotational component of the transform. As a unit quaternion, its length is always normalized to `1.0`.
- [XRRigidTransform.matrix](Web-API-XRRigidTransform-matrix--e0c7f38821.md) *[read-only]*
  - : Returns the transform matrix in the form of a 16-member [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md). See the section [Matrix format](Web-API-XRRigidTransform-matrix--e0c7f38821.md) for how the array is used to represent a matrix.
- [XRRigidTransform.inverse](Web-API-XRRigidTransform-inverse--fac33e34ee.md) *[read-only]*
  - : Returns a `XRRigidTransform` which is the inverse of this transform. That is, if applied to an object that had been previously transformed by the original transform, it will undo the transform and return the original object.

## Usage notes

When an `XRRigidTransform` is interpreted, the orientation is always applied to the affected object before the position is applied.

## Example

This code snippet creates an `XRRigidTransform` to specify the offset and orientation in relation to the current reference space to use when creating a new reference space. It then requests the first animation frame callback by calling the session's [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) method.

```js
xrSession.requestReferenceSpace(refSpaceType).then((refSpace) => {
  xrReferenceSpace = refSpace;
  xrReferenceSpace = xrReferenceSpace.getOffsetReferenceSpace(
    new XRRigidTransform(viewerStartPosition, cubeOrientation),
  );
  animationFrameRequestID = xrSession.requestAnimationFrame(drawFrame);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform)
