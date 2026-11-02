---
title: MDN — Window Management API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d85831b7ca3d0e94bdd99082fe0998e25a4ae58add55ee23001950b17dbb5101
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 601
upstream_status:
- experimental
---

# MDN — Window Management API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: requestFullscreen() method](Web-API-Element-requestFullscreen--3504e4d927.md) · [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) · [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) · [Window: getScreenDetails() method](Web-API-Window-getScreenDetails--7beb471ca5.md) · [Window: moveTo() method](Web-API-Window-moveTo--66ecb34814.md) · [Window: open() method](Web-API-Window-open--d2ca9b46c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window_management_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window_management_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Window.getScreenDetails`
- spec-urls: `https://w3c.github.io/window-management/`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API)[MDN DefaultAPISidebar — Window Management API](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API)

The **Window Management API** allows you to get detailed information on the displays connected to your device and more easily place windows on specific screens, paving the way towards more effective multi-screen applications.

## Concepts and usage

Historically, we have used [Window.open()](Web-API-Window-open--d2ca9b46c1.md) to manage browser windows related to the current application — opening new windows, resizing and closing existing windows, etc. For example, to open a 400×300 window 50 pixels from the left and top of your screen:

```js
const myWindow = window.open(
  "https://example.com/",
  "myWindow",
  "left=50,top=50,width=400,height=300",
);
```

You can retrieve information about your screen from the [Window.screen](https://developer.mozilla.org/en-US/docs/Web/API/Window/screen) property, such as how much screen space you have available to place windows in.

However, the above features are limited. `Window.screen` only returns data about the primary screen, and not secondary displays available to a device. To move a window to a secondary display, you could use [Window.moveTo()](Web-API-Window-moveTo--66ecb34814.md), but you'd have to guess what coordinates to use based on where it is placed in your setup relative to the primary display.

The Window Management API provides more robust, flexible window management. It allows you to query whether your display is extended with multiple screens and get information on each screen separately: windows can then be placed on each screen as desired. It also provides event handlers to allow you to respond to changes in the available screens, new fullscreen functionality to choose which screen to put into fullscreen mode (if any), and permissions functionality to control access to the API.

For details on how to use it, see [Using the Window Management API](Web-API-Window_Management_API-Using--fabf05bbbc.md).

> [!NOTE]
> In modern browsers, a separate user gesture event is required for each `Window.open()` call, for security purposes. This prevents sites from spamming users with lots of windows. However, this poses an issue for multi-window applications. To work around this limitation, you can design your applications to open no more than one new window at once, reuse existing windows to display different pages, or advise users on how to update their browser settings to allow multiple windows.

### Use cases

The Window Management API is useful in cases such as:

- Multi-window graphics editors and audio processors that may wish to arrange editing tools and panels across different screens.
- Virtual trading desks that want to show market trends in multiple windows and put specific windows of interest in fullscreen mode.
- Slideshow apps that want to show speaker notes on the internal primary screen and the presentation on an external projector.

## Permissions policy integration

The [window-management](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/window-management) [Permissions-Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) can be used to control permission to use the Window Management API. Specifically:

- Usage of the [Window.getScreenDetails()](Web-API-Window-getScreenDetails--7beb471ca5.md) method. If blocked, its [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) will reject with a `NotAllowedError` exception.
- Querying the [Window.screen.isExtended](https://developer.mozilla.org/en-US/docs/Web/API/Screen/isExtended) property. If blocked, it will always return `false`.

Developers can explicitly grant permission for an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) to use Window Management via the `allow` attribute:

```html
<iframe src="3rd-party.example" allow="window-management"></iframe>
```

## Interfaces

- [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) *[secure context required]*
  - : Represents the details of all the screens available to the user's device.
- [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) *[secure context required]*
  - : Represents detailed information about one specific screen available to the user's device.

### Extensions to other interfaces

- The `Screen` [change](https://developer.mozilla.org/en-US/docs/Web/API/Screen/change_event) event *[secure context required]*
  - : Fired on a specific screen when it changes in some way — for example available width or height, or orientation.
- [Screen.isExtended](https://developer.mozilla.org/en-US/docs/Web/API/Screen/isExtended) *[secure context required]*
  - : A boolean property that returns `true` if the user's device has multiple screens, and `false` if not.
- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md), the `screen` option
  - : Specifies on which screen you want to put the element in fullscreen mode.
- [Window.getScreenDetails()](Web-API-Window-getScreenDetails--7beb471ca5.md) *[secure context required]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [ScreenDetails](Web-API-ScreenDetails--58b6f2cf8f.md) object instance.

## Examples

You can find full examples here:

- [Basic multi-window learning environment](https://mdn.github.io/dom-examples/window-management-api/) (see the [source code](https://github.com/mdn/dom-examples/tree/main/window-management-api)).
- [Multi-window Platformer Game](https://googlechromelabs.github.io/multi-window-platformer-game/) (see the [source code](https://github.com/googlechromelabs/multi-window-platformer-game)).
- [Window placement demo](https://michaelwasserman.github.io/window-placement-demo/) (see the [source code](https://github.com/michaelwasserman/window-placement-demo)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window_Management_API)
