---
title: 'MDN — ScreenDetailed: top property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/top
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ddb8fe1d399b89eeb43f55957bcbafb3a20f0ff270aae407a8526a7a1d447edf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
upstream_status:
- experimental
---

# MDN — ScreenDetailed: top property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Screen](Web-API-Screen--917ff84eff.md) · [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) · [ScreenDetailed: availTop property](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md) · [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) · [Multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/top) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/top/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/top/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ScreenDetailed.top`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/top)*[secure context required]*

The **`top`** read-only property of the
[ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) interface is a number representing the y-coordinate (top edge) of the total screen area inside the OS virtual screen arrangement, relative to the [multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md).

This is equal to the true top edge, ignoring any OS UI element drawn at the top of the screen. Windows cannot be placed in those areas; to get the top coordinate of the screen area that windows can be placed in, use [ScreenDetailed.availTop](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md).

> [!NOTE]
> In Firefox, a non-standard implementation of the `top` property is available on the `Screen` interface. See the [Non-standard example](#non-standard_example) below for usage details, and see the [`Screen`](Web-API-Screen--917ff84eff.md) reference page for browser support information relating to the non-standard implementation.

## Value

A number.

## Examples

### Window Management API example

```js
// Available in browsers that support the Window Management API
const screenDetails = await window.getScreenDetails();

// Return the absolute top value of the first screen
const screen1Top = screenDetails.screens[0].top;
```

### Non-standard example

```js
// Available in Firefox
// Return the absolute top value of the current screen
const screenTop = window.screen.top;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/top)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/top)

## See also

- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)
