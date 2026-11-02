---
title: MDN — Window Controls Overlay API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cdbd168aea0ba8754e14e033c5c3b11a63bdbed3d43074ef74252964cf9e9d25
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 522
upstream_status:
- experimental
---

# MDN — Window Controls Overlay API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`env()` CSS function](../web-css/Web-CSS-Reference-Values-env--659414c4d2.md) · [display_override](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-display_override--f3784c89e5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window_controls_overlay_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window_controls_overlay_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.WindowControlsOverlay`
- spec-urls: `https://wicg.github.io/window-controls-overlay/`

## Reference text

[MDN DefaultAPISidebar — Window Controls Overlay API](https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API)

The Window Controls Overlay API gives Progressive Web Apps installed on desktop operating systems the ability to hide the default window title bar and display their own content
over the full surface area of the app window, turning the control buttons (maximize, minimize, and close) into an overlay.

## Opting-in to the feature

Before using this feature, the following conditions must be true:

- The Web App Manifest's [`display_override`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-display_override--f3784c89e5.md) member must be set to `window-controls-overlay`.
- The Progressive Web App must be installed on a desktop operating system.

## Main concepts

Progressive Web Apps installed on desktop devices can be displayed in standalone app windows, just like native apps. Here is what an application window looks like:

[Source image: Illustration of a PWA installed on desktop, with window control buttons, a title bar, and web content below that](https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API/desktop-pwa-window.png)

As seen above, the app window is made of two main areas:

- The title bar area at the top.
- The application content area at the bottom, which displays the HTML content from the PWA.

The title bar area contains the system-critical maximize, minimize, and close buttons (their position may vary across operating systems), the name of the application (which comes from the `<title>` HTML element in the page), and possibly user-agent-specific PWA buttons.

With the Window Controls Overlay feature, Progressive Web Apps can display their web content over the whole app window surface area. Because the window control buttons and user-agent-specific PWA buttons must remain visible, they get turned into an overlay displayed on top of the web content.

[Source image: Illustration of a PWA installed on desktop with the Window Controls Overlay feature, with window control buttons, no title bar, and web content spanning the whole window](https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API/desktop-pwa-window-wco.png)

The part of the title bar that normally contains the application name is hidden, and the area that it normally occupies becomes available via the Window Controls Overlay API.

PWAs can use the API to position content in this area, and avoid having content hidden behind the control buttons overlay, similar to how web authors can account for the presence of notches on certain mobile devices.

## CSS environment variables

Progressive Web Apps can position their web content in the area that the title bar normally occupies by using the `titlebar-area-x`, `titlebar-area-y`, `titlebar-area-width`, and `titlebar-area-height` CSS environment variables.
See [Using env() to ensure content is not obscured by window control buttons in desktop PWAs](../web-css/Web-CSS-Reference-Values-env--659414c4d2.md).

## Interfaces

- [WindowControlsOverlay](https://developer.mozilla.org/en-US/docs/Web/API/WindowControlsOverlay) *[experimental]*
  - : Provides information about the visibility and geometry of the title bar and an event to know whenever it changes.
- [WindowControlsOverlayGeometryChangeEvent](https://developer.mozilla.org/en-US/docs/Web/API/WindowControlsOverlayGeometryChangeEvent) *[experimental]*
  - : Represents events providing information related to the desktop Progress Web App's title var region when its size or visibility changes.

### Extensions to other interfaces

- [Navigator.windowControlsOverlay](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/windowControlsOverlay)
  - : Returns the [WindowControlsOverlay](https://developer.mozilla.org/en-US/docs/Web/API/WindowControlsOverlay) interface, which exposes information about the title bar geometry in desktop Progressive Web Apps.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window_Controls_Overlay_API)

## See also

- [Customize the window controls overlay of your PWA's title bar](https://web.dev/articles/window-controls-overlay)
- [Breaking Out of the Box](https://alistapart.com/article/breaking-out-of-the-box/)
- [Display content in the title bar](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/window-controls-overlay)
