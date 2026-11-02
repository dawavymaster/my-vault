---
title: 'MDN — XRInputSource: gamepad property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gamepad
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5de12bcb6661140c2047a42f3d3477a78500871f0c974fa168a38adbf325c5d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — XRInputSource: gamepad property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamepad](Web-API-Gamepad--9397f467f5.md) · [Gamepad API](Web-API-Gamepad_API--abac16851f.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gamepad) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/gamepad/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsource/gamepad/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRInputSource.gamepad`

## Reference text

*[secure context required]*

The read-only [XRInputSource](Web-API-XRInputSource--1995d92932.md) property **`gamepad`** returns a [Gamepad](Web-API-Gamepad--9397f467f5.md) object describing the state of the buttons and axes on the XR input source, if it is a gamepad or comparable device. If the device isn't a gamepad-like device, this property's value is `null`.

The [Gamepad](Web-API-Gamepad--9397f467f5.md) instance returned behaves as described by the [Gamepad API](Web-API-Gamepad_API--abac16851f.md). However, there are a few things to note:

- `Gamepad` instances belonging to `XRInputSource` are not included in the array returned by [navigator.getGamepads()](https://developer.mozilla.org/en-US/docs/Web/API/navigator/getGamepads). Gamepads are strictly associated with the WebXR hardware and are not general-purpose gaming devices.
- [Gamepad.id](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/id) is an empty string (`""`)
- [Gamepad.index](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/index) is `-1`
- [Gamepad.connected](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/connected) is `true` until the `XRInputSource` is removed from the list of active XR input sources or the [XRSession](Web-API-XRSession--dbffcc4638.md) is ended.
- If an axis reported by [Gamepad.axes](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/axes) represents an axis of a touchpad, the value is 0 when the associated [GamepadButton.touched](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton/touched) property is `false`.
- [Gamepad.mapping](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad/mapping) returns "xr-standard".

## Examples

### Using a gamepad input source

```js
for (const source of frame.session.inputSources) {
  const gamepad = source.gamepad;
  if (gamepad) {
    if (gamepad.buttons[2].pressed) {
      // do something
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gamepad)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSource/gamepad)
