---
title: MDN — ScreenDetails
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3885eca02509d6c01b1234be1227496adbb21bdb81ce8f63cda1129289c442ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
upstream_status:
- experimental
---

# MDN — ScreenDetails

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md) · [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) · [ScreenDetails: currentscreenchange event](Web-API-ScreenDetails-currentscreenchange_event--ed628357dc.md) · [Window: getScreenDetails() method](Web-API-Window-getScreenDetails--7beb471ca5.md) · [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetails/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screendetails/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ScreenDetails`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails)*[secure context required]*

The **`ScreenDetails`** interface of the [Window Management API](Web-API-Window_Management_API--c66f2116e7.md) represents the details of all the screens available to the user's device.

This information is accessed via the [Window.getScreenDetails()](Web-API-Window-getScreenDetails--7beb471ca5.md) method.

> [!NOTE]
> `ScreenDetails` is a live object, meaning that it updates as the available screens change. You can therefore keep querying the same object to get updated values, rather than repeatedly calling `getScreenDetails()`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails)

## Instance properties

_Inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [currentScreen](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/currentScreen) *[read-only]* *[experimental]*
  - : A single [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) object representing detailed information about the screen that the current browser window is displayed in.

- [screens](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/screens) *[read-only]* *[experimental]*
  - : An array of [ScreenDetailed](Web-API-ScreenDetailed--82b2c42336.md) objects, each one representing detailed information about one specific screen available to the user's device.

    > [!NOTE]
    > `screens` only includes "extended" displays, not those that mirror another display.

## Events

- [currentscreenchange](Web-API-ScreenDetails-currentscreenchange_event--ed628357dc.md) *[experimental]*
  - : Fired when the window's current screen changes in some way — for example available width or height, or orientation.
- [screenschange](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails/screenschange_event) *[experimental]*
  - : Fired when screens are connected to or disconnected from the system.

## Examples

> [!NOTE]
> See [Multi-window learning environment](https://mdn.github.io/dom-examples/window-management-api/) for a full example (see the [source code](https://github.com/mdn/dom-examples/tree/main/window-management-api) also).

### Basic screen information access

When [Window.getScreenDetails()](Web-API-Window-getScreenDetails--7beb471ca5.md) is invoked, the user will be asked for permission to manage windows on all their displays (the status of this permission can be checked using [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md) to query `window-management`). If the user grants permission, a `ScreenDetails` object is returned. This object contains details of all the screens available to the user's system.

The below example opens a full-size window on each available display.

```js
const screenDetails = await window.getScreenDetails();

// Open a window on each screen of the device
for (const screen of screenDetails.screens) {
  openWindow(
    screen.availLeft,
    screen.availTop,
    screen.availWidth,
    screen.availHeight,
    url,
  );
}
```

### Responding to changes in available screens

You could use the `screenschange` event to detect when the available screens have changed (perhaps when a screen is plugged in or unplugged), report the change, and update window arrangements to suit the new configuration:

```js
const screenDetails = await window.getScreenDetails();

// Return the number of screens
let noOfScreens = screenDetails.screens.length;

screenDetails.addEventListener("screenschange", () => {
  // If the new number of screens is different to the old number of screens,
  // report the difference
  if (screenDetails.screens.length !== noOfScreens) {
    console.log(
      `The screen count changed from ${noOfScreens} to ${screenDetails.screens.length}`,
    );

    // Update noOfScreens value
    noOfScreens = screenDetails.screens.length;
  }

  // Open, close, or rearrange windows as needed,
  // to fit the new screen configuration
  updateWindows();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScreenDetails)

## See also

- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md)
