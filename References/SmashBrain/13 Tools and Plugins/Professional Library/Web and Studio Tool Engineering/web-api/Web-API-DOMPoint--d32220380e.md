---
title: MDN — DOMPoint
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc187b7b2c01756d21788a1764e0481262a65d7898e5ed9ecbd7d964f17f9b51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — DOMPoint

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMPoint: fromPoint() static method](Web-API-DOMPoint-fromPoint_static--c444f33fe8.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRFrame: getViewerPose() method](Web-API-XRFrame-getViewerPose--df6a05107d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompoint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dompoint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMPoint`

## Reference text

*[worker availability: see upstream page]*

A **`DOMPoint`** object represents a 2D or 3D point in a coordinate system; it includes values for the coordinates in up to three dimensions, as well as an optional perspective value. `DOMPoint` is based on [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) but allows its properties' values to be changed.

In general, a positive `x` component represents a position to the right of the origin, a positive `y` component is downward from the origin, and a positive `z` component extends outward from the screen (in other words, toward the user).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint)

## Constructor

- [DOMPoint()](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/DOMPoint)
  - : Creates and returns a new `DOMPoint` object given the values of zero or more of its coordinate components and optionally the `w` perspective value. You can also use an existing `DOMPoint` or `DOMPointReadOnly` or an object to create a new point by calling the [DOMPoint.fromPoint()](Web-API-DOMPoint-fromPoint_static--c444f33fe8.md) static method.

## Instance properties

_`DOMPoint` may also inherit properties from its parent, [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md)._

- [DOMPoint.x](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/x)
  - : The `x` coordinate of the `DOMPoint`.
- [DOMPoint.y](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/y)
  - : The `y` coordinate of the `DOMPoint`.
- [DOMPoint.z](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/z)
  - : The `z` coordinate of the `DOMPoint`.
- [DOMPoint.w](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/w)
  - : The perspective value of the `DOMPoint`.

## Instance methods

_`DOMPoint` inherits instance methods from its parent, [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md)._

## Static methods

_`DOMPoint` may also inherit static methods from its parent, [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md)._

- [DOMPoint.fromPoint()](Web-API-DOMPoint-fromPoint_static--c444f33fe8.md)
  - : Creates a new mutable `DOMPoint` object given an existing point (or an object containing matching properties), which provides the values for its properties.

## Examples

In the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md), `DOMPointReadOnly` values represent positions and orientations. In the following snippet, the pose of the XR device (such as a VR headset or phone with AR capabilities) can be retrieved by calling using [XRFrame.getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) during an [XRSession](Web-API-XRSession--dbffcc4638.md) animation frame, then accessing the resulting [XRPose](Web-API-XRPose--a42b32179b.md)'s [transform](Web-API-XRPose-transform--9600a2d4b6.md) property, which contains two `DOMPointReadOnly` attributes: [position](Web-API-XRRigidTransform-position--237cf8621e.md) as a vector and [orientation](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform/orientation) as a quaternion.

```js
function onXRFrame(time, xrFrame) {
  let viewerPose = xrFrame.getViewerPose(xrReferenceSpace);

  if (viewerPose) {
    let position = viewerPose.transform.position;
    let orientation = viewerPose.transform.orientation;

    console.log(
      `XR Viewer Position: {x: ${roundToTwo(position.x)}, y: ${roundToTwo(
        position.y,
      )}, z: ${roundToTwo(position.z)}`,
    );

    console.log(
      `XR Viewer Orientation: {x: ${roundToTwo(orientation.x)}, y: ${roundToTwo(
        orientation.y,
      )}, z: ${roundToTwo(orientation.z)}, w: ${roundToTwo(orientation.w)}`,
    );
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint)

## See also

- [DOMRect](Web-API-DOMRect--644afed58e.md)
- [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md)
