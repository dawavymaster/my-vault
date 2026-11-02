---
title: 'MDN — XRInputSourceArray: forEach() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/forEach
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34419e82386c922668a9ad48b12535eaa306a2ed6c1b0764a5472d61ffe01525
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
upstream_status:
- experimental
---

# MDN — XRInputSourceArray: forEach() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamepad](Web-API-Gamepad--9397f467f5.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSource: gamepad property](Web-API-XRInputSource-gamepad--1cfaa36fda.md) · [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) · [Arrow function expressions](../web-javascript/Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/forEach) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/foreach/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/foreach/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRInputSourceArray.forEach`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/forEach)

The [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md)
method **`forEach()`** executes the specified callback once for
each input source in the array, starting at index 0 and progressing until the end of the
list.

## Syntax

```js-nolint
forEach(callback)
forEach(callback, thisArg)
```

### Parameters

- `callback`
  - : A function to execute once for each entry in the
    array `xrInputSourceArray`. The callback accepts up to three parameters:
    - `currentValue`
      - : A [XRInputSource](Web-API-XRInputSource--1995d92932.md) object which is the value of the item from within
        the `xrInputSourceArray` which is currently being processed.
    - `currentIndex` *[optional]*
      - : An integer value providing the index into the array at which the element given
        by `currentValue` is located. If you don't need to know the index
        number, you can omit this.
    - `sourceList` *[optional]*
      - : The [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) object which is being processed. If you
        don't need this information, you may omit this.

- `thisArg` *[optional]*
  - : The value to be used for
    [`this`](../web-javascript/Web-JavaScript-Reference-Operators-this--623ce96d45.md)
    while executing the callback. Note that if you use [arrow function notation](../web-javascript/Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) (`=>`) to provide the callback, you can
    omit `thisArg`, since all arrow functions lexically bind `this`.

### Return value

Undefined.

## Examples

This example snippet gets the list of inputs for a session and tries to handle each
type of input device it supports using.

```js
let inputSources = xrSession.inputSources;

inputSources.forEach((input) => {
  if (input.gamepad) {
    checkGamepad(input.gamepad);
  } else if (
    input.targetRayMode === "tracked-pointer" &&
    input.handedness === player.handedness
  ) {
    /* Handle main hand controller */
    handleMainHandInput(input);
  } else {
    /* Handle other inputs */
  }
});
```

For each input in the list, the callback dispatches gamepad inputs to
a `checkGamepad()` with the input's [Gamepad](Web-API-Gamepad--9397f467f5.md) object, taken from
its [gamepad](Web-API-XRInputSource-gamepad--1cfaa36fda.md) property, as an input

For other devices, we look for `tracked-pointer` devices in the player's
main hand, dispatching those to a `handleMainHandInput()` method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/forEach)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/forEach)

## See also

- [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md)
- The
  [`Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) method `forEach()`
- [XRInputSource](Web-API-XRInputSource--1995d92932.md)
