---
title: MDN — `display-mode` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/display-mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31e465e418b935627b2339265a979a66fe397f9634496e6961edf8c13a044bdc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 592
---

# MDN — `display-mode` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Picture-in-Picture API](../web-api/Web-API-Document_Picture-in-Picture_API--6777910169.md) · [Using the Document Picture-in-Picture API](../web-api/Web-API-Document_Picture-in-Picture_API-Using--54ec14fbed.md) · [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) · [Window Controls Overlay API](../web-api/Web-API-Window_Controls_Overlay_API--73e7f472b0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/display-mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/display-mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/display-mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.display-mode`

## Reference text

The **`display-mode`** [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) can be used to test whether a web app is being displayed in a normal browser tab or in some alternative way, such as a standalone app or fullscreen mode.

For example:

- A [progressive web app](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) [can set its display mode](../web-progressive_web_apps/Web-Progressive_web_apps-How_to-Create_a_standalone_app--8591e68d16.md) by setting the [`display`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md) member in its manifest. In this case, the value of `display-mode` identifies the value that was set (but note that this may not be the same as the value requested in the manifest, since a browser may not support the requested mode).

- Any web app can use the [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) or the [Document Picture-in-Picture API](../web-api/Web-API-Document_Picture-in-Picture_API--6777910169.md) to set the display mode, and in this case the value of `display-mode` identifies the mode that was set.

The `display-mode` value applies to the top-level browsing context and any child browsing contexts.

## Syntax

The `display-mode` feature is specified as a keyword value chosen from the list below.

- `browser`
  - : The application opens in a conventional browser tab or new window, depending on the browser and platform.
- `fullscreen`
  - : All of the available display area is used and no user agent [chrome](https://developer.mozilla.org/en-US/docs/Glossary/chrome) is shown. This can be used to apply CSS only when the app has been put in fullscreen mode by the [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) or by using the `fullscreen` value of the [`display`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md) member of the Wep App Manifest.
- `minimal-ui`
  - : The application will look and feel like a standalone application, but will have a minimal set of UI elements for controlling navigation. The elements will vary by browser.
- `picture-in-picture`
  - : This mode allows users to continue consuming specific content while they interact with other sites or applications on their device. The app is displayed in a floating and always-on-top window. This can be used to apply CSS only when the app has been put in Picture-in-Picture mode by the [Document Picture-in-Picture API](../web-api/Web-API-Document_Picture-in-Picture_API--6777910169.md).
- `standalone`
  - : The application will look and feel like a standalone application. This can include the application having a different window, its own icon in the application launcher, etc. In this mode, the user agent will exclude UI elements for controlling navigation, but can include other UI elements such as a status bar.
- `window-controls-overlay`
  - : In this mode, the application looks and feels like a standalone desktop application, and the [Window Controls Overlay](../web-api/Web-API-Window_Controls_Overlay_API--73e7f472b0.md) feature is enabled.

## Examples

### Apply CSS if the application is in fullscreen mode

```css
@media (display-mode: fullscreen) {
  body {
    margin: 0;
    border: 5px solid black;
  }
}
```

### Provide a light and dark color scheme to Picture-in-Picture content

In this example, we combine the `display-mode: picture-in-picture` value with the [prefers-color-scheme](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media feature to create light and dark color schemes that are applied based on the user's color scheme preference, only when the app is being shown in Picture-in-Picture mode.

```css
@media (display-mode: picture-in-picture) and (prefers-color-scheme: light) {
  body {
    background: antiquewhite;
  }
}

@media (display-mode: picture-in-picture) and (prefers-color-scheme: dark) {
  body {
    background: #333333;
  }

  a {
    color: antiquewhite;
  }
}
```

See [Using the Document Picture-in-Picture API](../web-api/Web-API-Document_Picture-in-Picture_API-Using--54ec14fbed.md) for more information and a full example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/display-mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/display-mode)

## See also

- [Using Media Queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
