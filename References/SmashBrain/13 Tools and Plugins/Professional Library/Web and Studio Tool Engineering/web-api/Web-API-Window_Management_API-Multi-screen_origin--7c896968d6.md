---
title: MDN — Multi-screen origin
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API/Multi-screen_origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 858fc888dcc5756795fbdbffdde42e2b3c40a12768a8a819d3da5f041b893e90
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 466
---

# MDN — Multi-screen origin

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ScreenDetailed: availLeft property](Web-API-ScreenDetailed-availLeft--951e71157d.md) · [ScreenDetailed: availTop property](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md) · [ScreenDetailed: left property](Web-API-ScreenDetailed-left--24fb8d5db3.md) · [ScreenDetailed: top property](Web-API-ScreenDetailed-top--e671c06ff4.md) · [Window: moveTo() method](Web-API-Window-moveTo--66ecb34814.md) · [Window: open() method](Web-API-Window-open--d2ca9b46c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API/Multi-screen_origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window_management_api/multi-screen_origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window_management_api/multi-screen_origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Window Management API](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API/Multi-screen_origin)

The [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) introduces the concept of the **multi-screen origin** — this is the (0,0) coordinate of the host operating system (OS)'s virtual screen arrangement, around which all available screens and windows are positioned. The multi-screen origin is the top-left corner of the OS primary screen by convention, although the spec stipulates that it could be any arbitrary point within the virtual screen arrangement.

The primary screen can usually be specified by the user via OS settings, and generally contains OS UI features such as the taskbar/icon dock.

> [!NOTE]
> Positive coordinate values are to the right and downwards on the screen arrangement, while negative ones are to the left and upwards.

## Effects on existing web platform features

The multi-screen origin is relevant to the following APIs:

- The values of [ScreenDetailed.left](Web-API-ScreenDetailed-left--24fb8d5db3.md), [ScreenDetailed.top](Web-API-ScreenDetailed-top--e671c06ff4.md), [ScreenDetailed.availLeft](Web-API-ScreenDetailed-availLeft--951e71157d.md), and [ScreenDetailed.availTop](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md) for each available screen are reported relative to the multi-screen origin.
- The values of [Window.screenLeft](Web-API-Window-screenLeft--e55b03b17b.md), [Window.screenTop](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenTop), [Window.screenX](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenX), [Window.screenY](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenY) for each window are reported relative to the multi-screen origin.
- When using [Window.moveTo()](Web-API-Window-moveTo--66ecb34814.md) and [Window.open()](Web-API-Window-open--d2ca9b46c1.md), windows are positioned relative to the multi-screen origin.

> [!NOTE]
> Not all browsers officially support multi-screen origin, but some have their own non-standard implementations. You are advised to check the browser compatibility information of the above features for the behavior in each browser.

## Visual examples

Say we have an external monitor of resolution 1920 x 1080 set as the primary monitor, and an internal laptop display of resolution 1440 x 900 set as a secondary monitor. Let's also say that the OS UI takes up 25px at the top of the screen, and is only drawn on the primary screen.

If the secondary screen was positioned directly to the right of the primary screen, top screen edges in line:

- The primary screen `left`/`top` values would be (0,0) while its `availLeft`/`availTop` values would be (0,25) — the OS UI thickness is added on.
- The secondary screen `left`/`top` values would be (1920,0) while its `availLeft`/`availTop` values would also be (1920,0) — the OS UI is not drawn on the secondary screen.

[Source image: Two rectangles representing the primary screen with the secondary screen positioned to the right, as described above](https://developer.mozilla.org/shared-assets/images/diagrams/api/window-management/primary-screen-left.svg)

However, if the secondary screen was positioned directly to the left of the primary screen, top screen edges in line:

- The primary screen `left`/`top` values would still be (0,0) while its `availLeft`/`availTop` values would be (0,25).
- The secondary screen `left`/`top` values would be (-1440,0) while its `availLeft`/`availTop` values would also be (-1440,0).

[Source image: Two rectangles representing the primary screen with the secondary screen positioned to the left, as described above](https://developer.mozilla.org/shared-assets/images/diagrams/api/window-management/primary-screen-right.svg)
