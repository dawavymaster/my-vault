---
title: MDN — GamepadButton
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b202a5e66a7b8609e31f61772249e119d02714ccdee485e6e1964be518fde2dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — GamepadButton

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamepad](Web-API-Gamepad--9397f467f5.md) · [Using the Gamepad API](Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepadbutton/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepadbutton/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GamepadButton`

## Reference text

The **`GamepadButton`** interface defines an individual button of a gamepad or other controller, allowing access to the current state of different types of buttons available on the control device.

A `GamepadButton` object is returned by querying any value of the array returned by the `buttons` property of the [Gamepad](Web-API-Gamepad--9397f467f5.md) interface.

## Instance properties

- [GamepadButton.pressed](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton/pressed) *[read-only]*
  - : A boolean value indicating whether the button is currently pressed (`true`) or unpressed (`false`).
- [GamepadButton.touched](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton/touched) *[read-only]*
  - : A boolean value indicating whether the button is currently touched (`true`) or not touched (`false`).
- [GamepadButton.value](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton/value) *[read-only]*
  - : A double value used to represent the current state of analog buttons, such as the triggers on many modern gamepads. The values are normalized to the range 0.0 —1.0, with 0.0 representing a button that is not pressed, and 1.0 representing a button that is fully pressed.

## Example

The button values in the following example are stored as an array of `GamepadButton` objects. This simple example checks to see if the [GamepadButton.value](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton/value) of a button is greater than `0`, or if the [GamepadButton.pressed](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton/pressed) property indicates the button has been pressed.

```js
function gameLoop() {
  const gp = navigator.getGamepads()[0];

  if (gp.buttons[0].value > 0 || gp.buttons[0].pressed) {
    b--;
  } else if (gp.buttons[1].value > 0 || gp.buttons[1].pressed) {
    a++;
  } else if (gp.buttons[2].value > 0 || gp.buttons[2].pressed) {
    b++;
  } else if (gp.buttons[3].value > 0 || gp.buttons[3].pressed) {
    a--;
  }

  ball.style.left = `${a * 2}px`; // ball is a UI widget
  ball.style.top = `${b * 2}px`;

  requestAnimationFrame(gameLoop);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GamepadButton)

## See also

[Using the Gamepad API](Web-API-Gamepad_API-Using_the_Gamepad_API--638c61293f.md)
