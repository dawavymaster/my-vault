---
title: 'MDN — GamepadHapticActuator: playEffect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/playEffect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8cc6107b8ecf039cfb488ecce75286b996c376ff566528f5977a85fb096ee37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 287
---

# MDN — GamepadHapticActuator: playEffect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Gamepad API](Web-API-Gamepad_API--abac16851f.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/playEffect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepadhapticactuator/playeffect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gamepadhapticactuator/playeffect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GamepadHapticActuator.playEffect`

## Reference text

The **`playEffect()`** method of the [GamepadHapticActuator](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator) interface causes the hardware to play a specific vibration effect.

## Syntax

```js-nolint
playEffect(type, params)
```

### Parameters

- `type`
  - : A string representing the desired effect. Possible values are `"dual-rumble"` and `"trigger-rumble"`, and their effects can vary depending on the hardware type. See [GamepadHapticActuator.effects](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/effects) for further details of the effect types.

- `params`
  - : An object to describe a desired haptic effect.

    Expected values are:
    - `duration` *[optional]*
      - : The duration of the effect in milliseconds.
        Defaults to `0`.
    - `startDelay` *[optional]*
      - : The delay in milliseconds before the effect is started.
        Defaults to `0`.
    - `strongMagnitude` *[optional]*
      - : The rumble intensity of the low-frequency (strong) rumble motors, normalized to the range between `0.0` and `1.0`.
        Defaults to `0.0`.
    - `weakMagnitude` *[optional]*
      - : The rumble intensity of the high-frequency (weak) rumble motors, normalized to the range between `0.0` and `1.0`.
        Defaults to `0.0`.
    - `leftTrigger` (relevant to `"trigger-rumble"` effects only) *[optional]*
      - : The rumble intensity of the bottom-left front trigger, normalized to the range between `0.0` and `1.0`.
        Defaults to `0.0`.
    - `rightTrigger` (relevant to `"trigger-rumble"` effects only) *[optional]*
      - : The rumble intensity of the bottom-right front trigger, normalized to the range between `0.0` and `1.0`.
        Defaults to `0.0`.

> [!NOTE]
> A new call to `playEffect()` overrides a previous ongoing call.

### Return value

A promise that resolves with `"complete"` when the effect successfully completes, or `"preempted"` if the current effect is stopped or replaced by another effect.

The promise may reject with the following exception types:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The current document is not active or hidden.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The requested `type` is not supported by the current gamepad's actuator.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The requested `type` is not a valid effect type.

## Examples

```js
const gamepad = navigator.getGamepads()[0];

gamepad.vibrationActuator
  .playEffect("dual-rumble", {
    startDelay: 0,
    duration: 200,
    weakMagnitude: 1.0,
    strongMagnitude: 1.0,
  })
  .then((result) => console.log(result));
// Should log "complete" if effect successfully runs
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/playEffect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/playEffect)

## See also

- [Gamepad API](Web-API-Gamepad_API--abac16851f.md)
