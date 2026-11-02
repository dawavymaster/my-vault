---
title: MDN — ScreenDetailed
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29c94d6ba4a3cd433532310f6a1114607a27bca2dbffd4ee91fed68c2e084140
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
upstream_status:
- experimental
---

# MDN — ScreenDetailed

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md) · [Screen](Web-API-Screen--917ff84eff.md) · [ScreenDetailed: availLeft property](Web-API-ScreenDetailed-availLeft--951e71157d.md) · [ScreenDetailed: availTop property](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md) · [ScreenDetailed: left property](Web-API-ScreenDetailed-left--24fb8d5db3.md) · [ScreenDetailed: top property](Web-API-ScreenDetailed-top--e671c06ff4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetailed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ScreenDetailed`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed)*[secure context required]*

The **`ScreenDetailed`** interface of the [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) represents detailed information about one specific screen available to the user's device.

`ScreenDetailed` objects can be accessed via the [ScreenDetails.screens](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/screens) and [ScreenDetails.currentScreen](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentScreen) properties.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed)

## Instance properties

_Inherits properties from its parent, [Screen](Web-API-Screen--917ff84eff.md)._

- [availLeft](Web-API-ScreenDetailed-availLeft--951e71157d.md) *[read-only]* *[experimental]*
  - : A number representing the x-coordinate (left-hand edge) of the available screen area.
- [availTop](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md) *[read-only]* *[experimental]*
  - : A number representing the y-coordinate (top edge) of the available screen area.
- [devicePixelRatio](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/devicePixelRatio) *[read-only]* *[experimental]*
  - : A number representing the screen's device pixel ratio.
- [isInternal](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/isInternal) *[read-only]* *[experimental]*
  - : A boolean indicating whether the screen is internal to the device or external.
- [isPrimary](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/isPrimary) *[read-only]* *[experimental]*
  - : A boolean indicating whether the screen is set as the operating system (OS) primary screen or not.
- [label](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/label) *[read-only]* *[experimental]*
  - : A string providing a descriptive label for the screen, for example "Built-in Retina Display".
- [left](Web-API-ScreenDetailed-left--24fb8d5db3.md) *[read-only]* *[experimental]*
  - : A number representing the x-coordinate (left-hand edge) of the total screen area.
- [top](Web-API-ScreenDetailed-top--e671c06ff4.md) *[read-only]* *[experimental]*
  - : A number representing the y-coordinate (top edge) of the total screen area.

## Events

_Inherits events from its parent, [Screen](Web-API-Screen--917ff84eff.md)._

- `change` *[experimental]*
  - : Fired on a specific screen when any property of the screen changes — width or height, available width or available height, color depth, or orientation, screen position and available screen position, device pixel ratio, label or screen's designation.

## Examples

When [Window.getScreenDetails()](Web-API-Window-getScreenDetails--7beb471ca5.md) is invoked, the user will be asked for permission to manage windows on all their displays (the status of this permission can be checked using [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md) to query `window-management`). Provided they grant permission, the resulting [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) object contains `ScreenDetailed` objects representing all the screens available to the user's system.

The following example opens a window in the top-left corner of the OS primary screen:

```js
// Return ScreenDetails
const allScreens = await window.getScreenDetails();

// Return the primary screen ScreenDetailed object
const primaryScreenDetailed = allScreens.screens.find(
  (screenDetailed) => screenDetailed.isPrimary,
);

// Open a window in the top-left corner of the OS primary screen
window.open(
  "https://example.com",
  "_blank",
  `left=${primaryScreenDetailed.availLeft},
   top=${primaryScreenDetailed.availTop},
   width=200,
   height=200`,
);
```

> [!NOTE]
> See [Multi-window learning environment](https://mdn.github.io/dom-examples/window-management-api/) for a full example (see the [source code](https://github.com/mdn/dom-examples/tree/main/window-management-api) also).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed)

## See also

- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)
