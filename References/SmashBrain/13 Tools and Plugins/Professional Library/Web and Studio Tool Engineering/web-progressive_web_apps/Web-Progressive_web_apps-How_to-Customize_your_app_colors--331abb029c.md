---
title: MDN — Customize your app's theme and background colors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Customize_your_app_colors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fddd9c29c0a0a71860d4258957ea07562b3b04c27d81c5e5a1835aad1a14db95
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 661
---

# MDN — Customize your app's theme and background colors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`rgb()` CSS function](../web-css/Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) · [`<named-color>` CSS type](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) · [`<meta name="theme-color">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-meta-name-theme-color--7147e235c5.md) · [Progressive web apps](Web-Progressive_web_apps--84dda2bff7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Customize_your_app_colors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/customize_your_app_colors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/customize_your_app_colors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

When building [Progressive Web Apps (PWAs)](Web-Progressive_web_apps--84dda2bff7.md), it's important to not only consider the appearance of your app's content, but also the way the app appears on the user's device once the app is installed.

One way to customize the window in which your app appears is by using the [`theme_color`](Web-Progressive_web_apps-Manifest-Reference-theme_color--c1901a57e8.md) and [`background_color`](Web-Progressive_web_apps-Manifest-Reference-background_color--61a5f09e52.md) [web app manifest](Web-Progressive_web_apps-Manifest--65949041a0.md) members.

By defining the `theme_color` and `background_color` members in your PWA manifest, you can create a more polished experience for your users. These small details can help make your PWA feel more like an OS-native app, and more familiar to your users.

## Customize the app window background color

The [`background_color`](Web-Progressive_web_apps-Manifest-Reference-background_color--61a5f09e52.md) manifest member defines the color that appears in the application window before your app's stylesheets have loaded.

Because this color appears before your stylesheets have loaded, set its value to the same color value as the `background-color` CSS property in your application's stylesheet. This will ensure a smooth visual transition between launching the web application and loading its content.

The value can be any valid CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color). In this web app manifest file example, the application's background color is set to the [named color](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md) `peachpuff`. :

```json
{
  "name": "My app",
  "start_url": "/",
  "icons": [
    {
      "src": "icon.webp",
      "sizes": "256x256",
      "type": "image/webp"
    }
  ],
  "display": "standalone",
  "background_color": "peachpuff"
}
```

The application also loads a stylesheet that applies the same color to the background of the body element:

```css
body {
  background-color: peachpuff;
}
```

The following screenshot shows the above code in action. The PWA that uses this code is installed on Windows, and the screenshot shows what the application window looks like before the content of the app has loaded:

[Source image: The app window, on Windows, showing the peachpuff background color](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Customize_your_app_colors/background-color-windows.png)

## Define a theme color

The [`theme_color`](Web-Progressive_web_apps-Manifest-Reference-theme_color--c1901a57e8.md) member in your PWA manifest defines the default color of operating system and browser UI elements used in the application.

Different devices, operating systems, and browsers apply the `theme_color` member differently. For example:

- On mobile devices, the theme color is applied to the status bar.
- On desktop operating systems, the theme color is used to customize the title bar of your [standalone app window](Web-Progressive_web_apps-How_to-Create_a_standalone_app--8591e68d16.md).

Choose a `theme_color` that complements the overall design and branding of your PWA and works well across a variety of devices and platforms to ensure a consistent user experience.

As with `background_color`, any [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value is valid. In this web app manifest file example, the `theme_color` is set to the `rgb(255 218 185)`, the [RGB](../web-css/Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) equivalent of `peachpuff`:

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
  "display": "standalone",
  "background_color": "peachpuff",
  "theme_color": "rgb(255 218 185)"
}
```

The following screenshot shows the above code in action when the app is installed on Windows, where the `theme_color` manifest member is used as the color of the title bar:

[Source image: The app window, on Windows, showing the theme color in the title bar](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Customize_your_app_colors/background-theme-colors-windows.png)

### Relationship with the `theme-color` meta element value

The [`theme-color`](../web-html/Web-HTML-Reference-Elements-meta-name-theme-color--7147e235c5.md) value for the [`name`](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute of the [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) HTML element can be used to define a theme color per webpage. This is different from the `theme_color` manifest member which you define only once, globally, for your app.

If both are set, the `theme-color` meta element value overrides the `theme_color` manifest member. This lets you define a global color for your app and override it on specific pages.

Note that on some browsers, like Safari on macOS and Chrome on Android, the `theme-color` meta element value is used to style the browser UI too.

## See also

- [Web App Manifests](Web-Progressive_web_apps-Manifest--65949041a0.md).
- [Meta Theme Color and Trickery on css-tricks.com](https://css-tricks.com/meta-theme-color-and-trickery/) (2021)
- [Recommended fields on web.dev](https://web.dev/learn/pwa/web-app-manifest#recommended_fields)
