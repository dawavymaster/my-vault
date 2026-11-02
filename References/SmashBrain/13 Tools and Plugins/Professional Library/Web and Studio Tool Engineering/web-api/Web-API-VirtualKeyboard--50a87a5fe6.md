---
title: MDN — VirtualKeyboard
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82c2f6162d49fd956dde6b5ea0d96ff2a02e2bfa9e5da5b7100a2652fb9539c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 231
upstream_status:
- experimental
---

# MDN — VirtualKeyboard

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [VirtualKeyboard: show() method](Web-API-VirtualKeyboard-show--926f203f76.md) · [VirtualKeyboard API](Web-API-VirtualKeyboard_API--e8ab2c5381.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/virtualkeyboard/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/virtualkeyboard/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VirtualKeyboard`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard)*[secure context required]*

The **`VirtualKeyboard`** interface of the [VirtualKeyboard API](Web-API-VirtualKeyboard_API--e8ab2c5381.md) is useful on devices that have on-screen virtual keyboards, such as tablets, mobile phones, or other devices where a hardware keyboard may not be available.

The `VirtualKeyboard` interface makes it possible to opt out of the automatic way browsers handle on-screen virtual keyboards by reducing the height of the viewport to make room for the virtual keyboard. You can prevent the browser from changing the size of the viewport, detect the position and size of the virtual keyboard — adapting the layout of your web page as a follow-up — and programmatically show or hide the virtual keyboard.

You access the `VirtualKeyboard` interface by using [navigator.virtualKeyboard](https://developer.mozilla.org/en-US/docs/Web/API/navigator/virtualKeyboard).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard)

## Instance properties

_The `VirtualKeyboard` interface inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [VirtualKeyboard.boundingRect](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/boundingRect) *[read-only]* *[experimental]*
  - : A [DOMRect](Web-API-DOMRect--644afed58e.md) that describes the geometry of the virtual keyboard.
- [VirtualKeyboard.overlaysContent](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/overlaysContent) *[experimental]*
  - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) that defines whether the browser should stop handling the on-screen virtual keyboard.

## Instance methods

_The `VirtualKeyboard` interface inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [VirtualKeyboard.show()](Web-API-VirtualKeyboard-show--926f203f76.md) *[experimental]*
  - : Show the virtual keyboard.
- [VirtualKeyboard.hide()](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/hide) *[experimental]*
  - : Hide the virtual keyboard.

## Events

- [geometrychange](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/geometrychange_event) *[experimental]*
  - : Fires when the geometry of the on-screen virtual keyboard changes, which happens when the virtual keyboard appears or disappears.

## Example

The following example demonstrates how to opt out of the automatic virtual keyboard behavior, and detect the geometry of the virtual keyboard in the web page:

```js
if ("virtualKeyboard" in navigator) {
  navigator.virtualKeyboard.overlaysContent = true;

  navigator.virtualKeyboard.addEventListener("geometrychange", (event) => {
    const { x, y, width, height } = event.target.boundingRect;
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard)

## See also

- [The VirtualKeyboard API](Web-API-VirtualKeyboard_API--e8ab2c5381.md)
- [Full control with the VirtualKeyboard API](https://developer.chrome.com/docs/web-platform/virtual-keyboard/)
