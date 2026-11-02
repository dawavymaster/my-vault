---
title: MDN — `browser` module
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 52038f255be8f08f9e186700520eac7725b241998c9b0db4d647a3eb2561bb82
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 440
---

# MDN — `browser` module

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`browser.close` command](Web-WebDriver-Reference-BiDi-Modules-browser-close--62cf91c52c.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) · [`browser.getClientWindows` command](Web-WebDriver-Reference-BiDi-Modules-browser-getClientWindows--3b5fd291ba.md) · [`browser.getUserContexts` command](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) · [`browser.removeUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-removeUserContext--deaae0afa6.md) · [`browser.setDownloadBehavior` command](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `listing-page`
- browser-compat: `webdriver.bidi.browser`

## Reference text

The **`browser`** module contains commands for managing the browser, including client windows, user contexts, and download behavior.

## Client windows

A client window is an OS-level browser window, which includes the viewport (the area where web content is displayed) and browser UI elements such as the address bar and toolbars.

Each client window has the following properties:

- A unique string identifier (`clientWindow`).
- A state (`state`) indicating whether the window is normal, maximized, minimized, or fullscreen.
- An active state (`active`) indicating whether the window can receive keyboard input from the operating system.
- A position expressed as `x` and `y` coordinates in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel) from the left and top edges of the screen, respectively.
- A size expressed as `width` and `height` in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).

A list of client windows can be obtained using [`browser.getClientWindows`](Web-WebDriver-Reference-BiDi-Modules-browser-getClientWindows--3b5fd291ba.md) and their state can be changed using [`browser.setClientWindowState`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/setClientWindowState).

## User contexts

A user context is a collection of zero or more top-level contexts (tabs) within the browser. Tabs within the same user context share the same browser storage (such as cookies and session data), while tabs in different user contexts are completely isolated from one another and do not share any browser data. A user context with no tabs is called an empty user context.

Each user context has a unique string identifier (user context ID). The browser always has a default user context with the ID `"default"`, which cannot be removed.

Multiple tabs from different user contexts can share the same [client window](#client_windows).

For example, a regular browser tab lives in the `"default"` user context.
A tab opened in a separate container lives in a different user context.
Both tabs can appear in the same client window, but their cookies and session data are completely isolated from each other.

User contexts can be created using [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) and removed using [`browser.removeUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-removeUserContext--deaae0afa6.md).

## Commands

- [`browser.close`](Web-WebDriver-Reference-BiDi-Modules-browser-close--62cf91c52c.md)
- [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md)
- [`browser.getClientWindows`](Web-WebDriver-Reference-BiDi-Modules-browser-getClientWindows--3b5fd291ba.md)
- [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md)
- [`browser.removeUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-removeUserContext--deaae0afa6.md)
- [`browser.setClientWindowState`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/setClientWindowState)
- [`browser.setDownloadBehavior`](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md)

## Events

The `browser` module has no associated events.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser)
