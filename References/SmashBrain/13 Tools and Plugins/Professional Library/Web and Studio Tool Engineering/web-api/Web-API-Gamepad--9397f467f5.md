---
title: MDN — Gamepad
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Gamepad
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f8b2b401cc88f7e1db8936bcf7b7f2d21bb8d528c36dfd4a2531de7c85d85471
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — Gamepad

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [GamepadButton](Web-API-GamepadButton--3c8f6ead37.md) · [GamepadPose](Web-API-GamepadPose--069ecbc014.md) · [Gamepad API](Web-API-Gamepad_API--abac16851f.md) · [Using the Gamepad API](Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepad/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepad/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Gamepad`

## Reference text

The **`Gamepad`** interface of the [Gamepad API](Web-API-Gamepad_API--abac16851f.md) defines an individual gamepad or other controller, allowing access to information such as button presses, axis positions, and id.

A Gamepad object can be returned in one of two ways: via the `gamepad` property of the [gamepadconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepadconnected_event) and [gamepaddisconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepaddisconnected_event) events, or by grabbing any position in the array returned by the [Navigator.getGamepads()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getGamepads) method.

> [!NOTE]
> The support of gamepad features varies across different combinations of platforms and controllers. Even if the controller supports a certain feature (for example, haptic feedback), the platform may not support it for that controller.

## Instance properties

- [Gamepad.axes](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/axes) *[read-only]*
  - : An array representing the controls with axes present on the device (e.g., analog thumb sticks).
- [Gamepad.buttons](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/buttons) *[read-only]*
  - : An array of [gamepadButton](Web-API-GamepadButton--3c8f6ead37.md) objects representing the buttons present on the device.
- [Gamepad.connected](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/connected) *[read-only]*
  - : A boolean indicating whether the gamepad is still connected to the system.
- [Gamepad.displayId](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/displayId) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns the [VRDisplay.displayId](https://developer.mozilla.org/en-US/docs/Web/API/VRDisplay/displayId) of an associated [VRDisplay](https://developer.mozilla.org/en-US/docs/Web/API/VRDisplay) (if relevant) — the `VRDisplay` that the gamepad is controlling the displayed scene of.
- [Gamepad.hand](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/hand) *[read-only]* *[experimental]*
  - : An enum defining what hand the controller is being held in, or is most likely to be held in.
- [Gamepad.hapticActuators](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/hapticActuators) *[read-only]* *[experimental]*
  - : An array containing [GamepadHapticActuator](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator) objects, each of which represents haptic feedback hardware available on the controller.
- [Gamepad.vibrationActuator](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/vibrationActuator) *[read-only]*
  - : A [GamepadHapticActuator](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator) object, which represents haptic feedback hardware available on the controller.
- [Gamepad.id](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/id) *[read-only]*
  - : A string containing identifying information about the controller.
- [Gamepad.index](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/index) *[read-only]*
  - : An integer that is auto-incremented to be unique for each device currently connected to the system.
- [Gamepad.mapping](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/mapping) *[read-only]*
  - : A string indicating whether the browser has remapped the controls on the device to a known layout.
- [Gamepad.pose](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/pose) *[read-only]* *[experimental]*
  - : A [GamepadPose](Web-API-GamepadPose--069ecbc014.md) object representing the pose information associated with a WebVR controller (e.g., its position and orientation in 3D space).
- [Gamepad.timestamp](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/timestamp) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the last time the data for this gamepad was updated.

## Example

```js
window.addEventListener("gamepadconnected", (e) => {
  console.log(
    "Gamepad connected at index %d: %s. %d buttons, %d axes.",
    e.gamepad.index,
    e.gamepad.id,
    e.gamepad.buttons.length,
    e.gamepad.axes.length,
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad)

## See also

- [Using the Gamepad API](Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md)
- [Gamepad API](Web-API-Gamepad_API--abac16851f.md)
