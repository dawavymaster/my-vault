---
title: MDN — XRInputSource
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50eb23d54339908734c6dcac8456a1c62f046136f58977e13694b8345ef86370
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 715
---

# MDN — XRInputSource

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamepad](Web-API-Gamepad--9397f467f5.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRHand](Web-API-XRHand--e58bc36363.md) · [XRInputSource: gamepad property](Web-API-XRInputSource-gamepad--1cfaa36fda.md) · [XRInputSource: gripSpace property](Web-API-XRInputSource-gripSpace--6e46c36ec3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRInputSource`

## Reference text

*[secure context required]*

The [WebXR Device API's](Web-API-WebXR_Device_API--c6e2cceb99.md) **`XRInputSource`** interface describes a single source of control input which is part of the user's WebXR-compatible virtual or augmented reality system. The device is specific to the platform being used, but provides the direction in which it is being aimed and optionally may generate events if the user triggers performs actions using the device.

## Instance properties

- [gamepad](Web-API-XRInputSource-gamepad--1cfaa36fda.md) *[read-only]*
  - : A [Gamepad](Web-API-Gamepad--9397f467f5.md) object describing the state of the buttons and axes on the XR input source, if it is a gamepad or comparable device. If the device isn't a gamepad-like device, this property's value is `null`.
- [gripSpace](Web-API-XRInputSource-gripSpace--6e46c36ec3.md) *[read-only]*
  - : An [XRSpace](Web-API-XRSpace--ea67420025.md) whose origin tracks the pose which is used to render objects which should appear as if they're held in the hand indicated by `handedness`. The orientation of this space indicates the angle at which the hand is gripping the object. Read on in the main article on [gripSpace](Web-API-XRInputSource-gripSpace--6e46c36ec3.md) for more details on how to use this space.
- [hand](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/hand) *[read-only]*
  - : An [XRHand](Web-API-XRHand--e58bc36363.md) object providing access to the underlying hand-tracking device.
- [handedness](Web-API-XRInputSource-handedness--8c0cea5169.md) *[read-only]*
  - : A string that indicates which hand the device represented by this `XRInputSource` is being used in, if any. The value will be `left`, `right`, or `none`.
- [profiles](Web-API-XRInputSource-profiles--abf64ec798.md) *[read-only]*
  - : An array of strings, each specifying the name of an input profile describing the preferred visual representation and behavior of this input source.
- [targetRayMode](Web-API-XRInputSource-targetRayMode--2afd44ca18.md) *[read-only]*
  - : A string indicating the methodology used to produce the target ray: `gaze`, `tracked-pointer`, or `screen`.
- [targetRaySpace](Web-API-XRInputSource-targetRaySpace--6795e3ddc0.md) *[read-only]*
  - : An [XRSpace](Web-API-XRSpace--ea67420025.md) object defining the origin of the target ray and the direction in which it extends. This space is established using the method defined by `targetRayMode`.

## Instance methods

_The `XRInputSource` interface defines no methods._

## Usage notes

### Actions and the target ray

If the device provides an indication of the direction in which it is pointed, this is done using a **target ray**. This is a ray extending from the position of the device outward in the direction in which it is pointed.

**A target ray emitted by a hand controller.**

[Source image: A screenshot showing a target ray being emitted by a hand controller](https://mdn.github.io/shared-assets/images/examples/hand-controller-target-ray.gif)

If the device includes a trigger or other squeezable input, such as a hand gesture device that recognizes when the user squeezes their fist, that action is called a **primary squeeze action**. A primary squeeze action should correspond to a gripping act in reality, such as taking hold of an object or pressing a trigger on a tool or weapon. When a squeeze action begins, such as by the user pressing the trigger or tightening their grip, a [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md) event is sent to the `XRSession`. Once the action is completed and the user has released the trigger or the grip, a [squeeze](Web-API-XRSession-squeeze_event--6e47bd4b58.md) event is sent. This is followed by a [squeezeend](Web-API-XRSession-squeezeend_event--aea79dbfbf.md), which is also sent if the action is aborted rather than completed.

If the device has a button or other pressable input control, it is a **primary input source**, and this button is a **primary action**. A primary action may occur when the user presses a button, clicks on a touchpad or the top button of a thumb stick, or uses a hand gesture or spoken command that invokes the button-like action. When a primary action begins, a [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md) event is sent to the [XRSession](Web-API-XRSession--dbffcc4638.md). When the action has completed (such as when the user releases the button), a [select](Web-API-XRSession-select_event--601893eda2.md) event is sent. Finally, once that is done—or if the user aborts the action—a [selectend](Web-API-XRSession-selectend_event--c77c22d051.md) event is sent to the session object.

An action may be aborted either by the user in some device-specific fashion or if the input device is disconnected before the action is completed.

### Local coordinate system

Each input source has its own local coordinate system, which is described by the [gripSpace](Web-API-XRInputSource-gripSpace--6e46c36ec3.md) property, which is an [XRSpace](Web-API-XRSpace--ea67420025.md) used to map the input's coordinate system into the world coordinate system. The grip space's coordinate system can then be used to render objects so they appear to be held in the user's hand.

[Source image: A diagram showing the coordinate system defined by the gripSpace property](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/xr-hand-axes.svg)

For more details on the input source's coordinate system, see the article that covers the [gripSpace](Web-API-XRInputSource-gripSpace--6e46c36ec3.md) property in detail.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md)
- [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md)
- [XRSpace](Web-API-XRSpace--ea67420025.md)
