---
title: MDN — Create a standalone app
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Create_a_standalone_app
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a40c6794812b053e77c70fae11376a96659f602d1811756beef9483a2797cf2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 575
---

# MDN — Create a standalone app

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: matchMedia() method](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) · [Window Controls Overlay API](../web-api/Web-API-Window_Controls_Overlay_API--73e7f472b0.md) · [`@media` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`display-mode` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md) · [Progressive web apps](Web-Progressive_web_apps--84dda2bff7.md) · [Web application manifest](Web-Progressive_web_apps-Manifest--65949041a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Create_a_standalone_app) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/create_a_standalone_app/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/create_a_standalone_app/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

[Progressive Web Apps](Web-Progressive_web_apps--84dda2bff7.md) (PWAs) that are installed on a user's device can define how they appear when the user launches them. They can choose to be displayed in a web browser, just like websites, or have their own dedicated windows similar to how OS-native applications work.

Users tend to have specific expectations of how installed applications behave on their devices. One of these expectations is that applications have their own dedicated windows.

By using the [web app manifest](Web-Progressive_web_apps-Manifest--65949041a0.md)'s [`display`](Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md) member, you can define whether the installed PWA is displayed in a browser or has its own dedicated window when the PWA is launched from the user's device.

## Use the standalone display mode

To use a standalone display mode and give your PWA its own dedicated window, add the [`display`](Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md) member to your [web app manifest](Web-Progressive_web_apps-Manifest--65949041a0.md) and set its value to `standalone`:

```json
{
  "name": "My app",
  "start_url": "/",
  "icons": [
    {
      "src": "icon.webp",
      "sizes": "48x48",
      "type": "image/webp"
    }
  ],
  "display": "standalone"
}
```

Note that there are other display modes available, such as `browser`, `minimal-ui`, and `fullscreen`. The display mode you choose changes how much of the browser user interface is shown to the user, from showing all of it, to having your own dedicated window. To learn more about all the available display mode and about how they fallback when one is not supported, see the documentation about the [`display`](Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md) member.

## Best practices

### Handle multi-page navigation

If your application is built using several navigable HTML pages, make sure to include UI elements for controlling navigation within your application.

If you don't have your own navigation elements, use the `minimal-ui` display mode to make sure users can still go between pages using previous and next buttons rendered by the browser in your app's title bar.

## Customize your app depending on the display mode

When you define a display mode other than `browser` in your web app manifest, it only applies when the application is installed. Like any other webpage, a manifest's `display` member has no effect when the PWA is not installed.

Using the CSS [display-mode](../web-css/Web-CSS-Reference-At-rules--media-display-mode--afb195e286.md) media feature or the [Window.matchMedia()](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) JavaScript feature, you can selectively apply CSS styles or run JavaScript code in your app based on its display mode.

Here is an example showing how to use the [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) CSS at-rule to only reveal an element on a webpage when the `standalone` display mode is enabled:

```css
.app-button {
  display: none;
}

@media (display-mode: standalone) {
  .app-button {
    display: block;
  }
}
```

In this example, the `.app-button` element will be hidden by default unless the app is currently displayed in `standalone` mode.

Here is another example showing how to use the [window.matchMedia()](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) method to detect if the `standalone` display mode is enabled:

```js
function isStandaloneApp() {
  return window.matchMedia("(display-mode: standalone)").matches;
}
```

> [!NOTE]
> There is no reliable, cross-browser way for a PWA to determine whether it is installed, and the display mode does not neatly map to the installation status:
>
> - An installed PWA can still be opened in a browser tab and thus not `standalone`.
> - A PWA can be displayed as `fullscreen` instead (which would hide the status bar, including the battery percentage, network connectivity, etc.).
> - An ordinary webpage can also be displayed as `fullscreen`.

## See also

- [Web App Manifests](Web-Progressive_web_apps-Manifest--65949041a0.md).
- [Display modes](https://web.dev/learn/pwa/app-design/#display_modes).
- Customize your app's title bar on desktop operating systems by using the [Window Controls Overlay API](../web-api/Web-API-Window_Controls_Overlay_API--73e7f472b0.md).
