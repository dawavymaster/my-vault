---
title: 'MDN — ScreenDetailed: availLeft property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/availLeft
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b641eca7e2934b9e4cf681daeaf2d64aca6d30265f5c5a8f4d30dd3ea707b7ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
upstream_status:
- experimental
---

# MDN — ScreenDetailed: availLeft property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Screen](Web-API-Screen--917ff84eff.md) · [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) · [ScreenDetailed: left property](Web-API-ScreenDetailed-left--24fb8d5db3.md) · [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) · [Multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/availLeft) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/availleft/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/availleft/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ScreenDetailed.availLeft`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/availLeft)*[secure context required]*

The **`availLeft`** read-only property of the
[ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) interface is a number representing the x-coordinate (left-hand edge) of the available screen area inside the OS virtual screen arrangement, relative to the [multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md).

This is equal to the [ScreenDetailed.left](Web-API-ScreenDetailed-left--24fb8d5db3.md) property, plus the width of any OS UI element drawn on the left of the screen. Windows cannot be placed in those areas, so `availLeft` is useful for giving you the left boundary of the actual area available to open or place windows.

> [!NOTE]
> A non-standard implementation of the `availLeft` property is available on the `Screen` interface in all browsers. See the [Non-standard example](#non-standard_example) below for usage details, and see the [`Screen`](Web-API-Screen--917ff84eff.md) reference page for browser support information relating to the non-standard implementation.

## Value

A number.

## Examples

### Window Management API example

```js
// Available in browsers that support the Window Management API
const screenDetails = await window.getScreenDetails();

// Return the availLeft value of the first screen
const screen1AvailLeft = screenDetails.screens[0].availLeft;
```

### Non-standard example

```js
// Available in all browsers
// Return the availLeft value of the current screen
const screenAvailLeft = window.screen.availLeft;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/availLeft)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/availLeft)

## See also

- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)
