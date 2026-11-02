---
title: MDN — XRReferenceSpace
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d7c2a61eb178b5ce594f1eb2518f159568595fb6a25525c1d2469330819327b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1079
---

# MDN — XRReferenceSpace

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Matrix math for the web](Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md) · [Using bounded reference spaces](Web-API-WebXR_Device_API-Bounded_reference_spaces--e76f6301ad.md) · [Viewpoints and viewers: Simulating cameras in WebXR](Web-API-WebXR_Device_API-Cameras--ea9512c91b.md) · [Fundamentals of WebXR](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRReferenceSpace`

## Reference text

*[secure context required]*

The WebXR Device API's **`XRReferenceSpace`** interface describes the coordinate system for a specific tracked entity or object within the virtual world using a specified tracking behavior. The tracking behavior is defined by the selected [reference space type](#reference_space_types). It expands upon the base class, [XRSpace](Web-API-XRSpace--ea67420025.md), by adding support for several different tracking behaviors as well as to request a new reference space which describes the offset transform between the tracked object and another location in the world.

All reference spaces—with the sole exception being bounded reference spaces—are described using the `XRReferenceSpace` type. Bounded spaces are implemented as [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) objects. These are special spaces which let you establish a perimeter within which it's "safe" for the viewer to move. For XR systems that allow the user to physically move around, such as those that track movement with a real-world camera, this boundary establishes the edges of the area the user is able to move around in, whether due to physical obstacles or due to limitations of the XR hardware. See the article [Using bounded reference spaces to protect the viewer](Web-API-WebXR_Device_API-Bounded_reference_spaces--e76f6301ad.md) for more on using boundaries to keep the user from colliding with obstacles both physical and virtual.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace)

## Instance properties

_`XRReferenceSpace` inherits the properties of [EventTarget](Web-API-EventTarget--2559768534.md) but defines no additional properties._

## Instance methods

_`XRReferenceSpace` also inherits methods from [EventTarget](Web-API-EventTarget--2559768534.md) in addition to the following methods._

- [getOffsetReferenceSpace()](Web-API-XRReferenceSpace-getOffsetReferenceSpace--2219e09b21.md)
  - : Creates and returns a new reference space object as the same type as the one on which you call the method (so, either `XRReferenceSpace` or [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md)). The new reference space can be used to transform a coordinate from the reference space of the object on which the method is called into a different coordinate space. This is useful for positioning objects while rendering, and to perform the needed transforms when changing the viewer's position and/or orientation in 3D space.

## Events

- [reset](Web-API-XRReferenceSpace-reset_event--4673b7a3d8.md)
  - : The `reset` event is sent to an `XRReferenceSpace` object when the browser detects a discontinuity between the tracked object's origin and the user's environment or location. This can happen, for example, after the user recalibrates their XR device, or if the device automatically adjusts its origin after losing and regaining tracking.

## Reference space types

The types of reference space are listed in the table below, with brief information about their use cases and which interface is used to implement them.

- `bounded-floor`
  - : An [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) similar to the `local` type, except the user is not expected to move outside a predetermined boundary, given by the [boundsGeometry](Web-API-XRBoundedReferenceSpace-boundsGeometry--9f3717c165.md) in the returned object.
- `local`
  - : An `XRReferenceSpace` tracking space whose native origin is located near the viewer's position at the time the session was created. The exact position depends on the underlying platform and implementation. The user isn't expected to move much if at all beyond their starting position, and tracking is optimized for this use case. For devices with six degrees of freedom (6DoF) tracking, the `local` reference space tries to keep the origin stable relative to the environment.
- `local-floor`
  - : An `XRReferenceSpace` similar to the `local` type, except the starting position is placed in a safe location for the viewer to stand, where the value of the y axis is 0 at floor level. If that floor level isn't known, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) will estimate the floor level. If the estimated floor level is non-zero, the browser is expected to round it such a way as to avoid [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) (likely to the nearest centimeter).
- `unbounded`
  - : An `XRReferenceSpace` tracking space which allows the user total freedom of movement, possibly over extremely long distances from their origin point. The viewer isn't tracked at all; tracking is optimized for stability around the user's current position, so the native origin may drift as needed to accommodate that need.
- `viewer`
  - : An `XRReferenceSpace` tracking space whose native origin tracks the viewer's position and orientation. This is used for environments in which the user can physically move around, and is supported by all instances of [XRSession](Web-API-XRSession--dbffcc4638.md), both immersive and inline, though it's most useful for inline sessions. It's particularly useful when determining the distance between the viewer and an input, or when working with offset spaces. Otherwise, typically, one of the other reference space types will be used more often.

## Usage notes

### Creating an XRReferenceSpace

There are two situations in which you need to obtain an `XRReferenceSpace`. The first is when you set up your scene and need to obtain a reference space to represent the user's viewpoint on the world for the duration of the [XRSession](Web-API-XRSession--dbffcc4638.md). To do that, call the [XRSession](Web-API-XRSession--dbffcc4638.md) method [requestReferenceSpace()](Web-API-XRSession-requestReferenceSpace--01c48146dd.md), specifying the reference space type you wish to obtain.

```js
xrSession.requestReferenceSpace("local").then((refSpace) => {
  xrReferenceSpace = refSpace;
  // …
});
```

The other situation in which you may need to acquire a new reference space is if you need to move the origin to a new position; this is commonly done, for example, when your project allows the user to move through the environment using input devices such as the keyboard, mouse, touchpad, or game controls that are not connected through the XR device. Since the origin will typically be the user's location in the space, you need to change the origin to reflect their movement and any orientation changes they make.

To move or rotate the user's view of the world, you need to change the `XRReferenceSpace` used to represent that viewpoint. However, `XRReferenceSpace` is immutable, so you need to instead create a new reference space representing the changed viewpoint. This is easily done using the [getOffsetReferenceSpace()](Web-API-XRReferenceSpace-getOffsetReferenceSpace--2219e09b21.md) method.

```js
let offsetTransform = new XRRigidTransform(
  { x: 2, y: 0, z: 1 },
  { x: 0, y: 0, z: 0, w: 1 },
);
xrReferenceSpace = xrReferenceSpace.getOffsetReferenceSpace(offsetTransform);
```

This replaces the `XRReferenceSpace` with a new one whose origin and orientation are adjusted to place the new origin at (2, 0, 1) relative to the current origin and rotated given a unit [quaternion](https://developer.mozilla.org/en-US/docs/Glossary/quaternion) that orients the space to put the viewer facing straight up relative to the previous world orientation.

### Geometry

The native origin of any `XRReferenceSpace` is always configured so that +X is considered to be to the right, +Y is upward, and +Z is "backward" or toward the user.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace)

## See also

- [Fundamentals of WebXR](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md)
- [Geometry and reference spaces in WebXR](Web-API-WebXR_Device_API-Geometry--7de202314d.md)
- [Viewpoints and viewers: Simulating cameras in WebXR](Web-API-WebXR_Device_API-Cameras--ea9512c91b.md)
- [Matrix math for the web](Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md)
- [Movement, orientation, and motion](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md)
- [Using bounded reference spaces to protect the user](Web-API-WebXR_Device_API-Bounded_reference_spaces--e76f6301ad.md)
