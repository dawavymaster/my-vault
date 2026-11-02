---
title: MDN — GamepadPose
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d8025b0a859a2f8b38b925cf196914de1b03b13bdabf335b7d03da958d46af9d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
upstream_status:
- experimental
---

# MDN — GamepadPose

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamepad](Web-API-Gamepad--9397f467f5.md) · [Gamepad API](Web-API-Gamepad_API--abac16851f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepadpose/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepadpose/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GamepadPose`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose)

The **`GamepadPose`** interface of the [Gamepad API](Web-API-Gamepad_API--abac16851f.md) represents the pose of a [WebVR](https://developer.mozilla.org/en-US/docs/Web/API/WebVR_API) controller at a given timestamp (which includes orientation, position, velocity, and acceleration information).

This interface is accessible through the [Gamepad.pose](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/pose) property.

## Instance properties

- [GamepadPose.hasOrientation](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/hasOrientation) *[read-only]* *[experimental]*
  - : Returns a boolean indicating whether the gamepad is capable of returning orientation information (`true`) or not (`false`).
- [GamepadPose.hasPosition](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/hasPosition) *[read-only]* *[experimental]*
  - : Returns a boolean indicating whether the gamepad is capable of returning position information (`true`) or not (`false`).
- [GamepadPose.position](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/position) *[read-only]* *[experimental]*
  - : Returns the position of the [Gamepad](Web-API-Gamepad--9397f467f5.md) as a 3D vector.
- [GamepadPose.linearVelocity](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/linearVelocity) *[read-only]* *[experimental]*
  - : Returns the linear velocity of the [Gamepad](Web-API-Gamepad--9397f467f5.md), in meters per second.
- [GamepadPose.linearAcceleration](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/linearAcceleration) *[read-only]* *[experimental]*
  - : Returns the linear acceleration of the [Gamepad](Web-API-Gamepad--9397f467f5.md), in meters per second per second.
- [GamepadPose.orientation](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/orientation) *[read-only]* *[experimental]*
  - : Returns the orientation of the [Gamepad](Web-API-Gamepad--9397f467f5.md), as a quaternion value.
- [GamepadPose.angularVelocity](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/angularVelocity) *[read-only]* *[experimental]*
  - : Returns the angular velocity of the [Gamepad](Web-API-Gamepad--9397f467f5.md), in radians per second.
- [GamepadPose.angularAcceleration](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose/angularAcceleration) *[read-only]* *[experimental]*
  - : Returns the angular acceleration of the [Gamepad](Web-API-Gamepad--9397f467f5.md), in meters per second per second.

## Examples

TBD.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GamepadPose)

## See also

- [WebVR API](https://developer.mozilla.org/en-US/docs/Web/API/WebVR_API)
- [Gamepad API](Web-API-Gamepad_API--abac16851f.md)
