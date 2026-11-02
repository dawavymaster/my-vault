---
title: 'MDN — XRInputSource: targetRaySpace property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/targetRaySpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6cd0f926a7d20c8d0034ec67fd8439f0520be092b4091b95906e4561e3abc8a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 450
---

# MDN — XRInputSource: targetRaySpace property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSource: gripSpace property](Web-API-XRInputSource-gripSpace--6e46c36ec3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/targetRaySpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/targetrayspace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/targetrayspace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRInputSource.targetRaySpace`

## Reference text

*[secure context required]*

The read-only [XRInputSource](Web-API-XRInputSource--1995d92932.md) property
**`targetRaySpace`** returns an [XRSpace](Web-API-XRSpace--ea67420025.md)
(typically an [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md)) representing the position and
orientation of the target ray in the virtual space. Its native origin tracks
the position of the origin point of the target ray, and its orientation indicates the
orientation of the controller device itself. These values, interpreted in the context of
the input source's [targetRayMode](Web-API-XRInputSource-targetRayMode--2afd44ca18.md), can be
used both to fully interpret the device as an input source.

To obtain an `XRSpace` representing the input controller's position and
orientation in virtual space, use the [gripSpace](Web-API-XRInputSource-gripSpace--6e46c36ec3.md) property.

## Value

An [XRSpace](Web-API-XRSpace--ea67420025.md) object—typically an [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) or
[XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md)—which represents the position and orientation of
the input controller's target ray in virtual space.

The native origin of the returned `XRSpace` is located at the point from
which the target ray is emitted, and the orientation of the space indicates the
direction in which the target ray is pointing.

## Usage notes

All input sources—regardless of their [targetRayMode](Web-API-XRInputSource-targetRayMode--2afd44ca18.md)—have a valid `targetRaySpace`.
The exact meaning of this space varies, however, depending on the mode:

- Every gaze input (`targetRayMode` value of `gaze`), shares the
  same [XRSpace](Web-API-XRSpace--ea67420025.md) object as their target ray space, since the gaze input
  comes from the viewer's head. This shared space represents the same location as the
  space returned by the [XRSession](Web-API-XRSession--dbffcc4638.md) method
  [requestReferenceSpace()](Web-API-XRSession-requestReferenceSpace--01c48146dd.md), but is
  maintained as a different object to allow for future enhancements to the API.
- The target ray space reported by tracked pointer inputs (`targetRayMode`
  of `tracked-pointer`) is actually based upon the true spatial position and
  orientation of the input device.

To determine the position and orientation of the target ray while rendering a frame,
pass it into the [XRFrame](Web-API-XRFrame--5189242084.md) method [getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose) method,
then use the returned [XRPose](Web-API-XRPose--a42b32179b.md) object's
[transform](Web-API-XRPose-transform--9600a2d4b6.md) to gather the spatial information you need.

## Examples

This fragment of code shows part of a function to be called once every frame. It looks for inputs which have a non-`null` `targetRaySpace`. Inputs which have a value for this property represent inputs that project a target ray outward from the user.

For each such input, this example looks for inputs whose [targetRayMode](Web-API-XRInputSource-targetRayMode--2afd44ca18.md) is `tracked-pointer`, indicating that the input is in fact intended to represent a targeting device rather than a gazing device, screen tap, or mouse click. For tracked pointers, a function `myRenderTargetRayAsBeam()` is called to render a beam from the input controller's virtual position outward in the direction it's pointing.

The code should continue to perform tasks such as drawing controllers or any objects representative of the user's hands' positions in the virtual space, as well as any other input-related tasks.

```js
function updateInputSources(session, frame, refSpace) {
  for (const source of session.getInputSources()) {
    const targetRayPose = frame.getPose(inputSource.targetRaySpace, refSpace);

    if (targetRayPose) {
      if (source.targetRayMode === "tracked-pointer") {
        myRenderTargetRayAsBeam(targetRayPose);
      }
    }

    // …
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/targetRaySpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/targetRaySpace)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md)
