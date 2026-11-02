---
title: MDN — screenshots
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/screenshots
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 14cd1c8c29ca0cb7f3ca76fedd23bd9cddbb2772fa1080b52a3ff8a46ead013c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 688
---

# MDN — screenshots

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [icons](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/screenshots) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/screenshots/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/screenshots/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- spec-urls: `https://w3c.github.io/manifest-app-info/#screenshots-member`

## Reference text

The `screenshots` manifest member lets you specify one or more images that showcase your web application.
These images help users preview your web app's interface and features in app stores.

> [!NOTE]
> The `screenshots` member is optional, and app stores may not display these images when presenting your app.

## Syntax

```json-nolint
/* Single screenshot */
"screenshots": [
  {
    "src": "desktop.webp",
    "sizes": "1280x720",
    "type": "image/webp"
  }
]

/* Two screenshots */
"screenshots": [
  {
    "src": "screenshots/home.webp",
    "sizes": "1280x720",
    "type": "image/webp",
    "form_factor": "wide",
    "label": "Home screen showing main navigation and featured content"
  },
  {
    "src": "screenshots/dashboard.webp",
    "sizes": "1280x720",
    "type": "image/webp",
    "platform": "ios",
    "label": "Dashboard view displaying key metrics"
  }
]
```

### Values

- `screenshots`
  - : An array of objects.
    Each object represents a screenshot of the web app in a common usage scenario.

    Each screenshot object can have one or more properties. Of these, only `src` is required. The possible properties include:
    - `src`
      - : A string that specifies the path to the image file.
        It has the same format as the `icons` member's [`src`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) property.

    - `sizes` *[optional]*
      - : A string that specifies one or more sizes of the image.
        It has the same format as the `icons` member's [`sizes`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) property.

    - `type` *[optional]*
      - : A string that specifies the [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) of the image.
        It has the same format as the `icons` member's [`type`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) property.

    - `label` *[optional]*
      - : A string that represents the accessible name of the screenshot object.
        Keep it descriptive because it can serve as alternative text for the rendered screenshot.
        For accessibility, it is recommended to specify this property for every screenshot.

    - `form_factor` *[optional]*
      - : A string that represents the screen shape of a broad class of devices to which the screenshot applies.
        Specify this property only when the screenshot applies to a specific screen layout.
        If `form_factor` is not specified, the screenshot is considered suitable for all screen types.

        Valid values include:
        - `narrow`
          - : Indicates that the screenshot is applicable only to narrow screens, such as mobile devices.
        - `wide`
          - : Indicates that the screenshot is applicable only to wide screens, such as desktop computers.

    - `platform`
      - : A string that represents the platform to which the screenshot applies.
        Specify this property only when the screenshot applies to a specific device or distribution platform.
        If `platform` is not specified, the screenshot is considered suitable for all platforms.

        Valid values include:

        | Type                   | Value              | Description                          |
        | ---------------------- | ------------------ | ------------------------------------ |
        | Operating systems      | `android`          | Google Android                       |
        |                        | `chromeos`         | Google ChromeOS                      |
        |                        | `ios`              | Apple iOS                            |
        |                        | `ipados`           | Apple iPadOS                         |
        |                        | `kaios`            | KaiOS                                |
        |                        | `macos`            | Apple macOS                          |
        |                        | `windows`          | Microsoft Windows                    |
        |                        | `xbox`             | Microsoft Xbox                       |
        | Distribution platforms | `chrome_web_store` | Google Chrome Web Store              |
        |                        | `itunes`           | iTunes App Store                     |
        |                        | `microsoft-inbox`  | Pre-installed with Microsoft Windows |
        |                        | `microsoft-store`  | Microsoft Store                      |
        |                        | `play`             | Google Play Store                    |

## Description

The `screenshots` member is supplementary metadata that does not affect the app's runtime behavior or how browsers present the app.
Screenshots are used in app stores and other distribution platforms to showcase your app's features to potential users.

Distribution platforms may choose how many screenshots to display.

The images below from the Apple App Store show how screenshots appear in an iPhone app listing.
In the gallery view (image on the left), users can scroll through multiple images horizontally.
They can tap any image to view it in full screen (image on the right).

<div style="display: flex; justify-content: center; flex-wrap: wrap;">
  [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/screenshots)
  [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/screenshots)
</div>

The same full-screen image on iPad shows why different screenshots are needed for narrow (iPhone) and wide (iPad) device form factors:

<div style="display: flex; justify-content: center;">
  [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/screenshots)
</div>

## Examples

### Adding previews for a meal planning web app

This example shows how to add screenshots for a meal planning app for different devices. The screenshots show the same feature of the app in desktop and mobile views:

```json
{
  "name": "Meal Planner",
  "screenshots": [
    {
      "src": "screenshots/desktop-home.webp",
      "sizes": "1920x1080",
      "form_factor": "wide",
      "label": "Desktop view showing weekly meal calendar"
    },
    {
      "src": "screenshots/mobile-home.webp",
      "sizes": "750x1334",
      "form_factor": "narrow",
      "label": "Mobile view showing weekly meal calendar"
    }
  ]
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/screenshots)

## Browser compatibility

The `screenshots` manifest member is used by app stores when publishing and listing web apps, so browser compatibility is not applicable.
While browsers may parse this member, it's optional and doesn't affect the app's functionality or presentation.
