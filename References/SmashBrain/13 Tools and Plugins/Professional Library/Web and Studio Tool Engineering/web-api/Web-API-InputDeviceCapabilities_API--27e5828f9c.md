---
title: MDN — InputDeviceCapabilities API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c0e354b2928877e8b013fa05f49c20f13341e76b5149fb1b7168456d6c05376c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
upstream_status:
- experimental
---

# MDN — InputDeviceCapabilities API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UIEvent](Web-API-UIEvent--e4c2b9104f.md) · [UIEvent: sourceCapabilities property](Web-API-UIEvent-sourceCapabilities--89dc88465d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/inputdevicecapabilities_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/inputdevicecapabilities_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.InputDeviceCapabilities`

## Reference text

[MDN DefaultAPISidebar — Input Device Capabilities API](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities_API)

The InputDeviceCapabilities API provides details about the underlying sources of input events. The API attempts to describe how the device behaves rather than what it is. For example, the first version of the API indicates whether a device fires touch events rather than whether it is a touch screen.

## Input device capabilities concepts and usage

Because DOM events abstract device input, they provide no way to learn what device or type of device fired an event. This can lead to instances where the same action triggers multiple event handlers. To deal with this, developers make assumptions and use heuristics to normalize behavior on web pages.

The InputDeviceCapabilities API addresses this problem by abstracting the capabilities of input devices. For example, let's say we have a web page that implements both a `touchstart` and a `mousedown` event. We can assume that if the touchstart event is triggered that the user's device has a touch interface. What about when the mousedown event is triggered? It would be useful to know if a `touchstart` event were also triggered so that we don't take the same action twice. We can do this by checking the sourceCapabilities property of the [UIEvent](Web-API-UIEvent--e4c2b9104f.md).

```js
myButton.addEventListener("mousedown", (e) => {
  // Touch event case handled above, don't change the style again on tap.
  if (!e.sourceCapabilities.firesTouchEvents) myButton.classList.add("pressed");
});
```

## Interfaces

- [InputDeviceCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities) *[experimental]*
  - : Provides logical information about an input device.

## Extensions to other interfaces

- [UIEvent.sourceCapabilities](Web-API-UIEvent-sourceCapabilities--89dc88465d.md) *[experimental]* *[read-only]*
  - : Returns an instance of the `InputDeviceCapabilities` interface, which provides information about the physical device responsible for generating a touch event.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities_API)
