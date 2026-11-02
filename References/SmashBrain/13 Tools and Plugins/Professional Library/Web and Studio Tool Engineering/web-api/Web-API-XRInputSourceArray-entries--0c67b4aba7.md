---
title: 'MDN — XRInputSourceArray: entries() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/entries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e11409057b3483888243ac57c156e8a2aca3e60df14438cada32bd52524270d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
upstream_status:
- experimental
---

# MDN — XRInputSourceArray: entries() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamepad](Web-API-Gamepad--9397f467f5.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSource: gamepad property](Web-API-XRInputSource-gamepad--1cfaa36fda.md) · [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) · [Iteration protocols](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [for...of](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/entries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/entries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourcearray/entries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRInputSourceArray.entries`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/entries)

The [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) interface's
**`entries()`** method returns a JavaScript
[`iterator`](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
which can then be used to iterate over the key/value pairs in the input source
array. Each item in the array is an [XRInputSource](Web-API-XRInputSource--1995d92932.md) object.

Most frequently, you will use this in tandem with statements such as
[`for...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md).

## Syntax

```js-nolint
entries()
```

### Parameters

None.

### Return value

An [`iterator`](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
which can be used to walk through the list of `XRInputSource` objects
included in the input source array.

## Examples

This example snippet gets the list of inputs for a session and tries to handle each
type of input device it supports using.

```js
let sources = xrSession.inputSources;

for (const input of sources.entries()) {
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
}
```

For each input in the list, gamepad inputs are dispatched to
a `checkGamepad()` with the input's [Gamepad](Web-API-Gamepad--9397f467f5.md) object, taken from
its [gamepad](Web-API-XRInputSource-gamepad--1cfaa36fda.md) property, as an input

For other devices, we look for `tracked-pointer` devices in the player's
main hand, dispatching those to a `handleMainHandInput()` method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/entries)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceArray/entries)
