---
title: 'MDN — ScreenDetails: currentscreenchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentscreenchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 430c666ff3baa4b1d6dac1670e5e5aa2abd26278068d7e046c83c6f2250a9409
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
upstream_status:
- experimental
---

# MDN — ScreenDetails: currentscreenchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Screen: availHeight property](Web-API-Screen-availHeight--6f5574b877.md) · [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) · [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) · [Multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentscreenchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetails/currentscreenchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetails/currentscreenchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.ScreenDetails.currentscreenchange_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentscreenchange_event)*[secure context required]*

The **`currentscreenchange`** event of the [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) interface is fired when the [ScreenDetails.currentScreen](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentScreen) changes in one of the following ways:

- The current screen changes to a different screen, i.e., the current browser window is moved to a different screen.
- One or more of the following properties change on the current screen:
  - [width](https://developer.mozilla.org/en-US/docs/Web/API/Screen/width)
  - [height](https://developer.mozilla.org/en-US/docs/Web/API/Screen/height)
  - [availWidth](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availWidth)
  - [availHeight](Web-API-Screen-availHeight--6f5574b877.md)
  - [colorDepth](https://developer.mozilla.org/en-US/docs/Web/API/Screen/colorDepth)
  - [orientation](https://developer.mozilla.org/en-US/docs/Web/API/Screen/orientation)
- One or more of the following values change:
  - The screen's **position** ((x,y) coordinates of the top-left corner) inside the OS virtual screen arrangement, relative to the [multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md)
  - The screen's **available position** ((x,y) coordinates of the top-left corner) inside the OS virtual screen arrangement, relative to the [multi-screen origin](Web-API-Window_Management_API-Multi-screen_origin--7c896968d6.md). This is equal to the screen position, plus the width/height of any OS UI elements drawn on the top-left of the screen — windows cannot be placed in those areas
  - [devicePixelRatio](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/devicePixelRatio)
  - [label](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/label)
  - The screen's designation as primary or secondary (see [isPrimary](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/isPrimary))
  - The screen's designation as internal or external (see [isInternal](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetailed/isInternal))

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("currentscreenchange", (event) => { })

oncurrentscreenchange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

```js
const screenDetails = await window.getScreenDetails();
screenDetails.addEventListener("currentscreenchange", (event) => {
  const details = screenDetails.currentScreen;
  console.log("The current screen has changed.", event, details);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentscreenchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentscreenchange_event)

## See also

- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)
