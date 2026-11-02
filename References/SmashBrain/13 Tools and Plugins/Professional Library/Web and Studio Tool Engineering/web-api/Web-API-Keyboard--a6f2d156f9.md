---
title: MDN — Keyboard
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Keyboard
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5deed4e7cb1b408c31c5a6bb94191b7273147c6d7c89222a4e8cae4e6a59034
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
upstream_status:
- experimental
---

# MDN — Keyboard

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Keyboard: lock() method](Web-API-Keyboard-lock--35191a452c.md) · [KeyboardLayoutMap](Web-API-KeyboardLayoutMap--af6217cca4.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboard/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboard/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Keyboard`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard)*[secure context required]*

The **`Keyboard`** interface of the [Keyboard API](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard%20API) provides functions that retrieve keyboard layout maps and toggle capturing of key presses from the physical keyboard.

A list of valid code values is found in the [UI Events KeyboardEvent code Values](https://w3c.github.io/uievents-code/) spec.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard)

## Instance properties

_Also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Instance methods

_Also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Keyboard.getLayoutMap()](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard/getLayoutMap) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an instance of [KeyboardLayoutMap](Web-API-KeyboardLayoutMap--af6217cca4.md) which is a map-like object with functions for retrieving the strings associated with specific physical keys.
- [Keyboard.lock()](Web-API-Keyboard-lock--35191a452c.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves after enabling the capture of key presses for any or all of the keys on the physical keyboard.
- [Keyboard.unlock()](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard/unlock) *[experimental]*
  - : Unlocks all keys captured by the `lock()` method and returns synchronously.

## Example

### Keyboard mapping

The following example demonstrates how to get the location- or layout-specific string associated with the key that corresponds to the 'W' key on an English QWERTY keyboard.

```js
if (navigator.keyboard) {
  const keyboard = navigator.keyboard;
  keyboard.getLayoutMap().then((keyboardLayoutMap) => {
    const upKey = keyboardLayoutMap.get("KeyW");
    window.alert(`Press ${upKey} to move up.`);
  });
} else {
  // Do something else.
}
```

### Keyboard locking

The following example captures the <kbd>W</kbd>, <kbd>A</kbd>, <kbd>S</kbd>, and <kbd>D</kbd> keys by calling `lock()` with a list that contains the key code attribute value for each of these keys:

```js
navigator.keyboard.lock(["KeyW", "KeyA", "KeyS", "KeyD"]);
```

This captures these keys regardless of which modifiers are used with the key press. Assuming a standard United States QWERTY layout, registering `KeyW` ensures that <kbd>W</kbd>, <kbd>Shift+W</kbd>, <kbd>Control+W</kbd>, <kbd>Control+Shift+W</kbd>, and all other key modifier combinations with <kbd>W</kbd> are sent to the app. The same applies to `KeyA`, `KeyS`, and `KeyD`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard)
