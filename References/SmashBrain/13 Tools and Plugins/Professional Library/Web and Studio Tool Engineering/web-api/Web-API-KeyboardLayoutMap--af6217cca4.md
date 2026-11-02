---
title: MDN — KeyboardLayoutMap
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e4a9dc42dea4d03fe1e5e41dbef1f796ae318387e1d7757791b985f6d665d93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
upstream_status:
- experimental
---

# MDN — KeyboardLayoutMap

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardlayoutmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyboardlayoutmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.KeyboardLayoutMap`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap)

The **`KeyboardLayoutMap`** interface of the [Keyboard API](https://developer.mozilla.org/en-US/docs/Web/API/Keyboard%20API) is a read-only object with functions for retrieving the string associated with specific physical keys.

A `KeyboardLayoutMap` instance is a read-only [`Map`-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), in which each key is a string identifying the unique physical key on the keyboard (a "key code"), and the corresponding value is the associated key attribute value (which may be affected by the keyboard layout, and so on).

A list of valid keys is found in the [UI Events KeyboardEvent code Values](https://w3c.github.io/uievents-code/) specification.

## Instance properties

- [KeyboardLayoutMap.size](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap/size) *[read-only]* *[experimental]*
  - : Returns the number of elements in the `KeyboardLayoutMap` object.

## Instance methods

- `KeyboardLayoutMap[Symbol.iterator]()` *[experimental]*
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains the key/value pairs.
- [KeyboardLayoutMap.entries()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap/entries) *[experimental]*
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains the key/value pairs.
- [KeyboardLayoutMap.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap/forEach) *[experimental]*
  - : Executes a provided function once for each element of `KeyboardLayoutMap`.
- [KeyboardLayoutMap.get()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap/get) *[experimental]*
  - : Returns the element with the given key from the `KeyboardLayoutMap` object.
- [KeyboardLayoutMap.has()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap/has) *[experimental]*
  - : Returns a boolean indicating whether the `KeyboardLayoutMap` object has an element with the specified key.
- [KeyboardLayoutMap.keys()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap/keys) *[experimental]*
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains the keys for each index in the `KeyboardLayoutMap` object.
- [KeyboardLayoutMap.values()](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap/values) *[experimental]*
  - : Returns a new [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that contains the values for each index in the `KeyboardLayoutMap` object.

## Examples

The following example demonstrates how to get the location- or layout-specific string associated with the keyboard code that corresponds to the 'W' key on an English QWERTY keyboard.

```js
navigator.keyboard.getLayoutMap().then((keyboardLayoutMap) => {
  const upKey = keyboardLayoutMap.get("KeyW");
  window.alert(`Press ${upKey} to move up.`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardLayoutMap)
