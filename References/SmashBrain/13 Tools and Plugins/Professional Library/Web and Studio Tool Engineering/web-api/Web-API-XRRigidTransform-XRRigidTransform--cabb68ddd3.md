---
title: 'MDN — XRRigidTransform: XRRigidTransform() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform/XRRigidTransform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a1c6467532624f397357dc5df78fe2d03cb33007ccfffe120d5bbb382e1f736b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 347
---

# MDN — XRRigidTransform: XRRigidTransform() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Movement, orientation, and motion: A WebXR example](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) · [XRReferenceSpace: getOffsetReferenceSpace() method](Web-API-XRReferenceSpace-getOffsetReferenceSpace--2219e09b21.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) · [XRSession: requestAnimationFrame() method](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform/XRRigidTransform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrrigidtransform/xrrigidtransform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrrigidtransform/xrrigidtransform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.XRRigidTransform.XRRigidTransform`

## Reference text

*[secure context required]*

The
**`XRRigidTransform()`** constructor creates
a new [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object, representing the position and
orientation of a point or object. Among other things,
`XRRigidTransform` is used when providing a transform to translate between
coordinate systems across spaces.

## Syntax

```js-nolint
new XRRigidTransform()
new XRRigidTransform(position)
new XRRigidTransform(position, orientation)
```

### Parameters

- `position` *[optional]*
  - : An object which specifies the coordinates
    at which the point or object is located. These dimensions are specified in meters. If
    this parameter is left out or is invalid, the
    position used is assumed to be `{x: 0, y: 0, z: 0, w: 1}`. `w`
    must _always_ be 1.
- `orientation` *[optional]*
  - : An object which specifies the direction in
    which the object is facing. The default value for `orientation` is
    `{x: 0, y: 0, z: 0, w: 1}`. The specified orientation gets normalized if
    it's not already.

### Return value

A new [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object which has been initialized to represent a
transform matrix that would adjust the position and orientation of an object from the
origin to the specified `position` and facing in the direction indicated by
`orientation`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the value of the `w` coordinate in the specified `position` is
    not 1.0.

## Examples

In this example, the beginning of the animation of a scene is shown, starting with a
request for a reference space of a given type, then shifting the coordinate system based
on a transform before requesting the first animation frame.

```js
let animationFrameRequestID = 0;

xrSession.requestReferenceSpace("local-floor").then((refSpace) => {
  xrReferenceSpace = refSpace.getOffsetReferenceSpace(
    new XRRigidTransform(viewerPosition, viewerOrientation),
  );
  animationFrameRequestID = xrSession.requestAnimationFrame(drawFrame);
});
```

After requesting a reference space of type `local-floor`, the returned
promise is eventually resolved, at which time we receive a new reference space object,
`refSpace`. After creating an `XRRigidTransform` from the viewer's
initial position and orientation, we pass the new transform into
[getOffsetReferenceSpace()](Web-API-XRReferenceSpace-getOffsetReferenceSpace--2219e09b21.md) to
create _another_ reference space, now offset so that its origin is located at the
same place in space as the coordinates given by `viewerPosition`, with the
orientation also revised in the same fashion.

Then [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) is
called to ask for a new animation frame to draw into. The `drawFrame()`
callback will be executed when the system is ready to draw the next frame.

You can find more examples in [Movement, orientation, and motion](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform/XRRigidTransform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRRigidTransform/XRRigidTransform)
