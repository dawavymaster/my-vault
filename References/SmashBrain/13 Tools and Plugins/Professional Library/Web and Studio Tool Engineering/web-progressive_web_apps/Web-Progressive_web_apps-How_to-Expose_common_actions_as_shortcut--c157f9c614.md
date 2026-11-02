---
title: MDN — Expose common app actions as shortcuts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Expose_common_actions_as_shortcuts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 626899a5ed017be19173b9e6211ad3a0955a5d305a21d014ff4c283f087fec2e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 577
---

# MDN — Expose common app actions as shortcuts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Progressive web apps](Web-Progressive_web_apps--84dda2bff7.md) · [Making PWAs installable](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md) · [Web application manifest](Web-Progressive_web_apps-Manifest--65949041a0.md) · [icons](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) · [scope](Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) · [shortcuts](Web-Progressive_web_apps-Manifest-Reference-shortcuts--622c672f70.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Expose_common_actions_as_shortcuts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/expose_common_actions_as_shortcuts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/expose_common_actions_as_shortcuts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

Many operating systems support showing shortcut menus, or jump-list, when the user right-clicks or long-presses an app icon. For example, on Windows, right-clicking on any pinned program in the taskbar shows a list of program-specific actions and recently opened files:

[Source image: The task bar in Windows, showing several pinned apps. The Firefox app icon was right-clicked, and the jump list is displayed, showing frequent tabs and common tasks](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Expose_common_actions_as_shortcuts/jump-list.png)

On Android, long-pressing an app icon also shows a list of common app actions:

[Source image: The Android app launcher, showing an app icon that's been long-pressed. The shortcut menu is displayed, showing common actions](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Expose_common_actions_as_shortcuts/android-shortcuts.png)

[Progressive Web Apps (PWAs)](Web-Progressive_web_apps--84dda2bff7.md) can be installed on devices just like platform-native apps and, like their native counterparts, they can also define app shortcut menus to let users access common actions.

Shortcuts are only displayed by right-clicking or long-pressing the app icon, meaning they're only available once the PWA is installed on the user's device. To learn how to make your PWA installable, see [making PWAs installable](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md).

## Why use shortcuts?

Defining shortcuts for your PWA can make users more productive by letting them access your app's main actions directly from their home screen. Additionally, defining shortcuts can help make your PWA feel more platform-native and therefore more familiar to your users.

## Define shortcuts in the web app manifest

To define shortcuts for your PWA, use the [`shortcuts`](Web-Progressive_web_apps-Manifest-Reference-shortcuts--622c672f70.md) member of the [web app manifest](Web-Progressive_web_apps-Manifest--65949041a0.md). This member is an array of objects defining each shortcut's name and URL, as well as the optional short name, description, and icons. For example, here's the web app manifest of a calendar app that defines two shortcuts:

```json
{
  "name": "Calendar",
  "start_url": "/",
  "display": "standalone",
  "icons": [
    {
      "src": "images/icon-256.png",
      "sizes": "256x256",
      "type": "image/png"
    }
  ],
  "shortcuts": [
    {
      "name": "New event",
      "url": "/new-event"
    },
    {
      "name": "View today's events",
      "url": "/today"
    }
  ]
}
```

The most important properties of each shortcut object are:

- `name`
  - : The name of the shortcut, which is displayed in the shortcut menu. Make sure to keep it short but also descriptive enough to let users know what the shortcut does.
- `url`
  - : The URL to launch the PWA with when the user selects the shortcut. This URL can be absolute, in which case it should exist within the [scope](Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) of the web app manifest. The URL can also be relative, in which case it's resolved relative to the PWA's [start URL](Web-Progressive_web_apps-Manifest-Reference-start_url--447ab9b3cc.md).

All other shortcut object properties are optional, but you should consider providing them to make the shortcut more useful to users:

- `short_name`
  - : A short name for the shortcut, which is displayed when there's not enough space to display the full name.
- `description`
  - : A description of the shortcut. This string can be accessed by assistive technologies, such as screen readers, to help users understand what the shortcut does.
- `icons`
  - : An array of image objects to display in the shortcut menu. Each image object is processed just like the [`icons`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) member of the web app manifest, and can be used to provide different-sized icons for different device requirements.

## See also

- [`shortcuts` manifest member](Web-Progressive_web_apps-Manifest-Reference-shortcuts--622c672f70.md)
- [Get things done quickly with app shortcuts](https://web.dev/articles/app-shortcuts) on web.dev (2022)
- [Define app shortcuts](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/shortcuts) on learn.microsoft.com (2023)
