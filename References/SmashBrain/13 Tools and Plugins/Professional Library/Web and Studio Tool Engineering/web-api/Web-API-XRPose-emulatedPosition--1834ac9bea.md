---
title: 'MDN — XRPose: emulatedPosition property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRPose/emulatedPosition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2cb8e5e78f67676e60c2281d3dfeaa9dd046d19bcc2b79ad7451551f8aeb505
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — XRPose: emulatedPosition property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRPose](Web-API-XRPose--a42b32179b.md) · [XRPose: transform property](Web-API-XRPose-transform--9600a2d4b6.md) · [XRRigidTransform: position property](Web-API-XRRigidTransform-position--237cf8621e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/emulatedPosition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrpose/emulatedposition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrpose/emulatedposition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRPose.emulatedPosition`

## Reference text

*[secure context required]*

The `emulatedPosition` read-only attribute of the
[XRPose](Web-API-XRPose--a42b32179b.md) interface is a Boolean value indicating whether or not both the
[position](Web-API-XRRigidTransform-position--237cf8621e.md) component of the pose's
[transform](Web-API-XRPose-transform--9600a2d4b6.md) is directly taken from the XR device, or
it's simulated or computed based on other sources.

## Value

A Boolean which is `true` if the pose's position is computed based on
estimates or is derived from sources other than direct sensor data. If the position is
precisely based on direct sensor inputs, the value is `false`.

## Usage notes

There are two basic categories of XR tracking systems. A basic XR headset provides
three degrees of freedom (3DoF), tracking the pitch, yaw, and roll of the user's head.
No information is available about movement forward, backward, or to the sides. Any such
data is taken from other sources, such as keyboard or mouse inputs or game controllers.
As such, the position is considered to be emulated, so the `emulatedPosition`
property is `true`.

Contrariwise, XR devices which can also track movement forward and backward as well as
laterally—six degree of freedom (6DoF) devices—don't require any information from other
sources to determine the user's position, so the value of `emulatedPosition`
is `false`.

The same notion applies not just to the user's head, but to any object. A hand
controller that can directly report its position would have a value of
`false` for this property as well. If its position is computed as an offset
from another object (such as by basing it off the model representing the user's body),
then this value is `true`.

This information is important because devices whose position is emulated are prone to
their offset drifting relative to the real world space over time. This is because
emulating a position based on accelerometer inputs and models tends to introduce minor
errors which accumulate over time.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/emulatedPosition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRPose/emulatedPosition)
