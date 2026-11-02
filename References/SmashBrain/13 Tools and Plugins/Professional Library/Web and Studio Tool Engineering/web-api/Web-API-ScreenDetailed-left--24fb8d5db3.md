---
title: 'MDN — ScreenDetailed: left property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/left
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: afc4616c2305307ce397ccf4cd53d36fa15d9f34e757e0398d55602f3ed3efb7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
upstream_status:
- experimental
---

# MDN — ScreenDetailed: left property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Screen](Web-API-Screen--917ff84eff.md) · [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) · [ScreenDetailed: availLeft property](Web-API-ScreenDetailed-availLeft--951e71157d.md) · [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) · [Multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/left) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/left/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/left/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ScreenDetailed.left`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/left)*[secure context required]*

The **`left`** read-only property of the
[ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) interface is a number representing the x-coordinate (left-hand edge) of the total screen area inside the OS virtual screen arrangement, relative to the [multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md).

This is equal to the true left-hand edge, ignoring any OS UI element drawn at the left of the screen. Windows cannot be placed in those areas; to get the left-hand coordinate of the screen area that windows can be placed in, use [ScreenDetailed.availLeft](Web-API-ScreenDetailed-availLeft--951e71157d.md).

> [!NOTE]
> In Firefox, a non-standard implementation of the `left` property is available on the `Screen` interface. See the [Non-standard example](#non-standard_example) below for usage details, and see the [`Screen`](Web-API-Screen--917ff84eff.md) reference page for browser support information relating to the non-standard implementation.

## Value

A number.

## Examples

### Window Management API example

```js
// Available in browsers that support the Window Management API
const screenDetails = await window.getScreenDetails();

// Return the absolute left value of the first screen
const screen1Left = screenDetails.screens[0].left;
```

### Non-standard example

```js
// Available in Firefox
// Return the absolute left value of the current screen
const screenLeft = window.screen.left;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/left)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/left)

## See also

- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)
