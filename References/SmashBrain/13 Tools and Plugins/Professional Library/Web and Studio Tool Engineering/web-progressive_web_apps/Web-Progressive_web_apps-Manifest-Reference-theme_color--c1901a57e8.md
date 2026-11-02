---
title: MDN — theme_color
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/theme_color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bdd373611f1abcf155b240f15094686f57f2f68d9ca424bc8b8233cb1c159a00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 462
---

# MDN — theme_color

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`prefers-color-scheme` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`<color>` CSS type](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md) · [`<meta name="theme-color">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-meta-name-theme-color--7147e235c5.md) · [Customize your app's theme and background colors](Web-Progressive_web_apps-How_to-Customize_your_app_colors--331abb029c.md) · [background_color](Web-Progressive_web_apps-Manifest-Reference-background_color--61a5f09e52.md) · [display](Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/theme_color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/theme_color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/theme_color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- browser-compat: `manifests.webapp.theme_color`

## Reference text

The `theme_color` member is used to specify the default color for your web application's user interface.
This color may be applied to various browser UI elements, such as the toolbar, address bar, and status bar.
It can be particularly noticeable in contexts like the task switcher or when the app is added to the home screen.

## Syntax

```json-nolint
/* Valid named color */
"theme_color": "rebeccapurple"

/* Using hexadecimal value */
"theme_color": "#42b5f4"

/* Using RGB value */
"theme_color": "rgb(66 133 244)"
```

### Values

- `theme_color`
  - : A string that specifies a valid [color value](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md).

    > [!NOTE]
    > Browsers may ignore the alpha component of the color based on the context.
    > In most environments, `theme_color` cannot be transparent.
    > It's recommended to use fully opaque colors (alpha value of 1 or 100%) to ensure consistent behavior across different platforms and browsers.

## Description

While optional, specifying a `theme_color` allows you to extend your app's visual identity beyond its content areas.
This color application can provide a more native app-like experience for your web app, especially when it's loaded in [standalone](Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md) mode.
Choose a `theme_color` that aligns with your app's brand guidelines, as this can enhance user recognition and recall, particularly when your app is viewed alongside other applications or system interfaces.

In browsers that support `theme_color`, the value specified in the manifest file serves as the default theme color for your web app across all pages where the manifest is applied.
You can override this default in the following ways:

- Using the [`theme-color`](../web-html/Web-HTML-Reference-Elements-meta-name-theme-color--7147e235c5.md) value of the `name` attribute in the HTML `<meta>` element: You can specify a theme color for a web page that's different from the manifest `theme_color` specified for your app. This enables you to set different theme colors for individual pages within your app.

  ```html
  <meta name="theme-color" content="#9370DB" />
  ```

- Combining the `<meta name="theme-color">` element with media queries: You can specify the theme color to be used based on user's color scheme preference.

  ```html
  <meta
    name="theme-color"
    content="#F4E6D8"
    media="(prefers-color-scheme: light)" />
  <meta
    name="theme-color"
    content="#5D4037"
    media="(prefers-color-scheme: dark)" />
  ```

These override methods provide you the flexibility to adapt your app's appearance for specific pages or user preferences, improving the overall user experience.

Browsers may also adjust the applied theme color based on user preferences.
If a user has set a preference for light or dark mode, browsers may override the manifest `theme_color` value to support any [@media/prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media query defined in your app's CSS.

```css
body {
  background: #f8f9fa;
  color: #212529;
}

@media (prefers-color-scheme: dark) {
  body {
    background: #212529;
    color: #f8f9fa;
  }
}
```

## Examples

### Using a named color

```json
{
  "theme_color": "red"
}
```

### Using an RGB value

```json
{
  "theme_color": "rgb(66 133 244)"
}
```

### Using a hexadecimal value

```json
{
  "name": "My First App",
  "display": "standalone",
  "background_color": "white",
  "theme_color": "#ff4500"
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/theme_color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/theme_color)

## See also

- [`display`](Web-Progressive_web_apps-Manifest-Reference-display--ef2cc03dc0.md) manifest member
- [`background_color`](Web-Progressive_web_apps-Manifest-Reference-background_color--61a5f09e52.md) manifest member
- [`scope`](Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) manifest member
- [Customize your app's theme and background colors](Web-Progressive_web_apps-How_to-Customize_your_app_colors--331abb029c.md) when building PWAs
