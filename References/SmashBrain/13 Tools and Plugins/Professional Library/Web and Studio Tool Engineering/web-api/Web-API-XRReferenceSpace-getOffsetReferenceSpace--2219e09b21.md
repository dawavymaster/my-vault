---
title: 'MDN — XRReferenceSpace: getOffsetReferenceSpace() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace/getOffsetReferenceSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d9b22e0a21402fca3e4ba7fb553f9ad2e52d94790e2b2b0170cb891e98d8d06e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 787
---

# MDN — XRReferenceSpace: getOffsetReferenceSpace() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: contextmenu event](Web-API-Element-contextmenu_event--ab532fbd05.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [Movement, orientation, and motion: A WebXR example](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) · [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) · [XRBoundedReferenceSpace: boundsGeometry property](Web-API-XRBoundedReferenceSpace-boundsGeometry--9f3717c165.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace/getOffsetReferenceSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespace/getoffsetreferencespace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespace/getoffsetreferencespace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRReferenceSpace.getOffsetReferenceSpace`

## Reference text

*[secure context required]*

The [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md)
interface's **`getOffsetReferenceSpace()`** method returns a
new reference space object which describes the relative difference in position between
the object on which the method is called and a given point in 3D space. The
object returned by `getOffsetReferenceSpace()` is an
[XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) if called on an `XRReferenceSpace`, or an
[XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) if called on an object of that type.

In other words, when you have an object in 3D space and need to position another object
relative to that one, you can call `getOffsetReferenceSpace()`, passing into
it the position and orientation you want the second object to have
_relative to the position and orientation of the object on which you call `getOffsetReferenceSpace()`_.

Then, when drawing the scene, you can use the offset reference space to not only
position objects relative to one another, but to apply the needed transforms to render
objects properly based upon the viewer's position. This is demonstrated in the example
[Implementing rotation based on non-XR inputs](#implementing_rotation_based_on_non-xr_inputs), which demonstrates a way to
use this method to let the user use their mouse to pitch and yaw their viewing angle.

## Syntax

```js-nolint
getOffsetReferenceSpace(originOffset)
```

### Parameters

- `originOffset`
  - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) specifying the offset to the origin of the new
    reference space. These values are added to the position and orientation of the current
    reference space and then the result is used as the position and orientation of the
    newly created [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md).

### Return value

A new [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) object describing a reference space with the same
native origin as the reference space on which the method was called, but with an origin
offset indicating the distance from the object to the point given
by `originOffset`.

If the object on which you call this method is an
[XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md), the returned object is one as well. The
[boundsGeometry](Web-API-XRBoundedReferenceSpace-boundsGeometry--9f3717c165.md) of the new
reference space is set to the original object's `boundsGeometry` with each of
its points multiplied by the inverse of `originOffset`.

## Examples

Below are some examples showing how to use `getOffsetReferenceSpace()`.

### Teleporting or setting the position of the viewer

Upon first creating a scene, you may need to set the user's position within the 3D
world. You can do that using `getOffsetReferenceSpace()`.

```js
xrSession.requestReferenceSpace("local").then((refSpace) => {
  xrReferenceSpace = refSpace;
  xrReferenceSpace = xrReferenceSpace.getOffsetReferenceSpace(
    new XRRigidTransform(startPosition, { x: 0, y: 0, z: 1.0, w: 1.0 }),
  );
  xrSession.requestAnimationFrame(drawFrame);
});
```

In this code, we obtain a local reference space, then
use `getOffsetReferenceSpace()` to create a new space whose origin is
adjusted to a position given by `startPosition` and whose orientation is
looking directly along the Z axis. Then the first animation frame is requested using
[XRSession](Web-API-XRSession--dbffcc4638.md)'s [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md).

### Implementing rotation based on non-XR inputs

The input controls supported directly by WebXR are all dedicated VR or AR input
devices. In order to use mouse, keyboard, or other input devices to move or otherwise
transform objects in the 3D space—or to allow the user to move through the space—you'll
need to write some code to read the inputs and move perform the movements.

This is another good use case for `getOffsetReferenceSpace()`. In this
example, we'll show code that lets the user look around by right-clicking and moving the
mouse to change the viewing angle.

First, we add an event handler for [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md)
events, which calls our code to perform the rotation if the right mouse button is down.
Note also that we set [oncontextmenu](Web-API-Element-contextmenu_event--ab532fbd05.md) up to be
ignored by calling [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) on those
events. This prevents the right-clicks from causing the context menu from appearing in
the browser.

```js
canvas.oncontextmenu = (event) => {
  event.preventDefault();
};
canvas.addEventListener("mousemove", (event) => {
  if (event.buttons & 2) {
    rotateViewBy(event.movementX, event.movementY);
  }
});
```

Next, the `rotateViewBy()` function, which updates the mouse look
direction's yaw and pitch based on the mouse delta values from
the `mousemove` event. The pitch is restricted so that you can't look beyond
straight up and straight down. Each time this is called, the new offsets are used to
update the current values of `mousePitch` and `mouseYaw`.

```js
let mouseYaw = 0.0;
let mousePitch = 0.0;
const inverseOrientation = quat.create();
const MOUSE_SPEED = 0.003;

function rotateViewBy(dx, dy) {
  mouseYaw += dx * MOUSE_SPEED;
  mousePitch += dy * MOUSE_SPEED;

  if (mousePitch < -Math.PI * 0.5) {
    mousePitch = -Math.PI * 0.5;
  } else if (mousePitch > Math.PI * 0.5) {
    mousePitch = Math.PI * 0.5;
  }
}
```

Finally, we need code that actually applies the computed yaw and pitch to the viewer's
orientation. This function, `applyMouseMovement()`, handles that:

```js
function applyMouseMovement(refSpace) {
  if (!mouseYaw && !mousePitch) {
    return refSpace;
  }

  quat.identity(inverseOrientation);
  quat.rotateX(inverseOrientation, inverseOrientation, -mousePitch);
  quat.rotateY(inverseOrientation, inverseOrientation, -mouseYaw);

  let newTransform = new XRRigidTransform(
    { x: 0, y: 0, z: 0 },
    {
      x: inverseOrientation[0],
      y: inverseOrientation[1],
      z: inverseOrientation[2],
      w: inverseOrientation[3],
    },
  );

  return refSpace.getOffsetReferenceSpace(newTransform);
}
```

This function creates an inverse orientation matrix—used to orient the viewer—from the
current pitch and yaw values, then uses that matrix as the source of the orientation
when calling [XRRigidTransform()](Web-API-XRRigidTransform-XRRigidTransform--cabb68ddd3.md).
The new [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md)'s reference space is then fetched and returned
to the caller.

This new reference space is one in which the viewer's position is unchanged, but their
orientation has been altered based on the pitch and yaw values generated from the
accumulated mouse inputs. `applyMouseMovement()` should be called when
drawing a frame, immediately before fetching the viewer's pose using
[getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md), and the rendering should be
performed in this reference space.

You can see code similar to this in use in our broader WebXR tutorial article called [Movement, orientation, and motion](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md). In particular, check out the section called [Starting up the WebXR session](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace/getOffsetReferenceSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpace/getOffsetReferenceSpace)
