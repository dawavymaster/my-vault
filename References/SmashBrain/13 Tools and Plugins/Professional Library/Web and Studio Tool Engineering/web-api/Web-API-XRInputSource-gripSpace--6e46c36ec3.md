---
title: 'MDN — XRInputSource: gripSpace property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gripSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 153a2571b3c6a3e76d81e2ca34b89ce1f4d3620197bf8be3555659332975f73c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 445
---

# MDN — XRInputSource: gripSpace property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSource: targetRayMode property](Web-API-XRInputSource-targetRayMode--2afd44ca18.md) · [XRPose](Web-API-XRPose--a42b32179b.md) · [XRSpace](Web-API-XRSpace--ea67420025.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gripSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/gripspace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/gripspace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRInputSource.gripSpace`

## Reference text

*[secure context required]*

The read-only [XRInputSource](Web-API-XRInputSource--1995d92932.md) property **`gripSpace`** returns an [XRSpace](Web-API-XRSpace--ea67420025.md) whose native origin tracks the pose used to render virtual objects so they appear to be held in (or part of) the user's hand. For example, if a user were holding a virtual straight rod, the native origin of this `XRSpace` would be located at the approximate center of mass of the user's fist.

## Value

An [XRSpace](Web-API-XRSpace--ea67420025.md) object representing the position and orientation of the input
device in virtual space, suitable for rendering an image of the device into the scene.
`gripSpace` is `null` if the input source is not inherently
trackable. For example, only inputs whose [targetRayMode](Web-API-XRInputSource-targetRayMode--2afd44ca18.md) is `tracked-pointer` provide a `gripSpace`.

Imagine that the controller is shaped like a straight rod, held in the user's fist. The
native origin of the grip space is located at the centroid—the center of mass—of the
user's fist, tracking the position of the user's hand.

**The coordinate system for the left hand's grip space.**

[Source image: A diagram showing how the grip space indicates the local coordinate system for the player's hand relative to the world.](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gripSpace/gripspace-lefthand-light.svg)

**The coordinate system for the right hand's grip space.**

[Source image: A diagram showing how the grip space indicates the local coordinate system for the player's hand relative to the world.](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gripSpace/gripspace-righthand-light.svg)

As shown in the diagram above, the coordinate system is oriented as follows:

- The x-axis is perpendicular to the palm of the user's hand, with the direction
  extending outward from the back of the hand being +X if the controller is in the
  user's right hand or -X if the controller is in the left hand.
- The z-axis along the length of the rod, parallel to the user's palm and along the
  length of their grip. -Z is in the direction of the user's thumb, and +Z is in the
  opposite direction.
- The y-axis is implied by the relationship between the other two axes; as is always
  the case, it's the cross product of the other two axes (lying 90° away from both the X
  and Z axes).

## Examples

In tis example, taken from the frame rendering callback, the `gripSpace` is
used to render a mesh that represents the position and orientation of the controller in
the virtual environment.

```js
for (const source in xrSession.inputSources) {
  if (source.gripSpace) {
    const gripPose = frame.getPose(source.gripSpace, xrRefSpace);

    if (gripPose) {
      myDrawMeshUsingTransform(controllerMesh, gripPose.transform.matrix);
    }
  }
}
```

For each input source which has a value for `gripSpace`, this loop obtains
the [XRPose](Web-API-XRPose--a42b32179b.md) representing the position and orientation that are described
by `gripSpace`. If a valid pose is returned, a method
`myDrawMeshUsingTransform()` is called to draw the controller's mesh
transformed using the grip pose's transform matrix.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gripSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gripSpace)
