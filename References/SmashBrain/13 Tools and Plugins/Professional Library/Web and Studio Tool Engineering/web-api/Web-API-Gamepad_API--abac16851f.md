---
title: MDN — Gamepad API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7eafb98b249db90dc81deb48960a6df3795eda05e8158d8583b259bd797174b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — Gamepad API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Implementing controls using the Gamepad API](../games/Games-Techniques-Controls_Gamepad_API--646ff1d516.md) · [Gamepad](Web-API-Gamepad--9397f467f5.md) · [GamepadButton](Web-API-GamepadButton--3c8f6ead37.md) · [GamepadPose](Web-API-GamepadPose--069ecbc014.md) · [Using the Gamepad API](Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepad_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepad_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Gamepad`

## Reference text

[MDN DefaultAPISidebar — Gamepad API](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API)

The **Gamepad API** is a way for developers to access and respond to signals from gamepads and other game controllers in a simple, consistent way. It contains three interfaces, two events and one specialist function, to respond to gamepads being connected and disconnected, and to access other information about the gamepads themselves, and what buttons and other controls are currently being pressed.

## Interfaces

- [`Gamepad`](Web-API-Gamepad--9397f467f5.md)
  - : Represents a gamepad/controller connected to the computer.
- [`GamepadButton`](Web-API-GamepadButton--3c8f6ead37.md)
  - : Represents a button on one of the connected controllers.
- [`GamepadEvent`](https://developer.mozilla.org/en-US/docs/Web/API/GamepadEvent)
  - : The event object representing events fired that are related to gamepads.

### Experimental Gamepad extensions

- [`GamepadHapticActuator`](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator)
  - : Represents hardware in the controller designed to provide haptic feedback to the user (if available), most commonly vibration hardware.
- [`GamepadPose`](Web-API-GamepadPose--069ecbc014.md)
  - : Represents the pose of a controller (e.g., position and orientation in 3D space) in the case of a [WebVR](https://developer.mozilla.org/en-US/docs/Web/API/WebVR_API) controller. This is _not_ used by the newer [WebXR](Web-API-WebXR_Device_API--c6e2cceb99.md) standard.

### Extensions to other interfaces

#### Navigator

- [Navigator.getGamepads()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getGamepads)
  - : An extension to the [Navigator](Web-API-Navigator--b2cd0cceb8.md) object that returns an array of [Gamepad](Web-API-Gamepad--9397f467f5.md) objects, one for each connected gamepad.

#### Window events

- [gamepadconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepadconnected_event)
  - : An event that will fire when a gamepad is connected.
- [gamepaddisconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepaddisconnected_event)
  - : An event that will fire when a gamepad is disconnected.

## Tutorials and guides

- [Using the Gamepad API](Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md)
- [Implementing controls using the Gamepad API](../games/Games-Techniques-Controls_Gamepad_API--646ff1d516.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API)

## See also

- [The Gamepad API](https://hacks.mozilla.org/2013/12/the-gamepad-api/) by Ted Mielczarek and Robert Nyman
- [Simple API demo page](https://luser.github.io/gamepadtest/) ([source](https://github.com/luser/gamepadtest))
