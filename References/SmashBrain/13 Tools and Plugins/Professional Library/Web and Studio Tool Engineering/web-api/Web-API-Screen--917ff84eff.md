---
title: MDN — Screen
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Screen
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 506cd8855511da261278a2d6faf9de4f4cc52eadd1d607ce8ecbd00bf009fcb9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 359
---

# MDN — Screen

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Screen: availHeight property](Web-API-Screen-availHeight--6f5574b877.md) · [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) · [ScreenDetailed: availLeft property](Web-API-ScreenDetailed-availLeft--951e71157d.md) · [ScreenDetailed: availTop property](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md) · [ScreenDetailed: left property](Web-API-ScreenDetailed-left--24fb8d5db3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Screen) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Screen`

## Reference text

The `Screen` interface represents a screen, usually the one on which the current window is being rendered, and is obtained using [window.screen](https://developer.mozilla.org/en-US/docs/Web/API/window/screen).

Note that browsers determine which screen to report as current by detecting which screen has the center of the browser window.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen)

## Instance properties

_Also inherits properties from its parent [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [Screen.availHeight](Web-API-Screen-availHeight--6f5574b877.md) *[read-only]*
  - : Specifies the height of the screen, in pixels, minus permanent or semipermanent user interface features displayed by the operating system, such as the Taskbar on Windows.
- [Screen.availWidth](https://developer.mozilla.org/en-US/docs/Web/API/Screen/availWidth) *[read-only]*
  - : Returns the amount of horizontal space in pixels available to the window.
- [Screen.colorDepth](https://developer.mozilla.org/en-US/docs/Web/API/Screen/colorDepth) *[read-only]*
  - : Returns the color depth of the screen.
- [Screen.height](https://developer.mozilla.org/en-US/docs/Web/API/Screen/height) *[read-only]*
  - : Returns the height of the screen in pixels.
- [Screen.isExtended](https://developer.mozilla.org/en-US/docs/Web/API/Screen/isExtended) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns `true` if the user's device has multiple screens, and `false` if not.
- [Screen.orientation](https://developer.mozilla.org/en-US/docs/Web/API/Screen/orientation) *[read-only]*
  - : Returns the [ScreenOrientation](https://developer.mozilla.org/en-US/docs/Web/API/ScreenOrientation) instance associated with this screen.
- [Screen.pixelDepth](https://developer.mozilla.org/en-US/docs/Web/API/Screen/pixelDepth) *[read-only]*
  - : Gets the bit depth of the screen.
- [Screen.width](https://developer.mozilla.org/en-US/docs/Web/API/Screen/width) *[read-only]*
  - : Returns the width of the screen.
- [Screen.mozEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Screen/mozEnabled) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Boolean. Setting to false will turn off the device's screen.
- [Screen.mozBrightness](https://developer.mozilla.org/en-US/docs/Web/API/Screen/mozBrightness) [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Controls the brightness of a device's screen. A double between 0 and 1.0 is expected.

## Non-standard properties

The following properties are specified as part of the [Window Management API](Web-API-Window_Management_API--c66f2116e7.md), which makes them available on the [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) interface; this is where we have chosen to document them. However, non-standard versions of these properties are available on the `Screen` interface in browsers that don't support that API. See this page's [Browser compatibility](#browser_compatibility) table for details of the non-standard support.

- [Screen.availLeft](Web-API-ScreenDetailed-availLeft--951e71157d.md) *[read-only]* [Upstream template: Non-standard_Inline] *[secure context required]*
  - : A number representing the x-coordinate (left-hand edge) of the available screen area.
- [Screen.availTop](Web-API-ScreenDetailed-availTop--7a1b6d4a8d.md) *[read-only]* [Upstream template: Non-standard_Inline] *[secure context required]*
  - : A number representing the y-coordinate (top edge) of the available screen area.
- [Screen.left](Web-API-ScreenDetailed-left--24fb8d5db3.md) *[read-only]* [Upstream template: Non-standard_Inline] *[secure context required]*
  - : A number representing the x-coordinate (left-hand edge) of the total screen area.
- [Screen.top](Web-API-ScreenDetailed-top--e671c06ff4.md) *[read-only]* [Upstream template: Non-standard_Inline] *[deprecated]* *[secure context required]*
  - : A number representing the y-coordinate (top edge) of the total screen area.

## Instance methods

_Also inherits methods from its parent [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [Screen.lockOrientation](https://developer.mozilla.org/en-US/docs/Web/API/Screen/lockOrientation) *[deprecated]* [Upstream template: non-standard_inline]
  - : Lock the screen orientation (only works in fullscreen or for installed apps)
- [Screen.unlockOrientation](https://developer.mozilla.org/en-US/docs/Web/API/Screen/unlockOrientation) *[deprecated]* [Upstream template: non-standard_inline]
  - : Unlock the screen orientation (only works in fullscreen or for installed apps)

## Events

- [change](https://developer.mozilla.org/en-US/docs/Web/API/Screen/change_event) *[experimental]* *[secure context required]*
  - : Fired on a specific screen when it changes in some way — width or height, available width or height, color depth, or orientation.
- [orientationchange](https://developer.mozilla.org/en-US/docs/Web/API/Screen/orientationchange_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Fires when the screen orientation changes.

## Examples

```js
if (screen.colorDepth < 8) {
  // use low-color version of page
} else {
  // use regular, colorful page
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen)
