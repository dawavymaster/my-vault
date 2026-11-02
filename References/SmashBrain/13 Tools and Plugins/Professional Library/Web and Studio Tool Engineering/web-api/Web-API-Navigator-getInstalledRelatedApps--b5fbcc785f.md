---
title: 'MDN — Navigator: getInstalledRelatedApps() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getInstalledRelatedApps
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c114e053d8b16ce6721ef5a4e81125f49b9dc29a86e69202e2150345cab9ecc8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 615
upstream_status:
- experimental
---

# MDN — Navigator: getInstalledRelatedApps() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Window: beforeinstallprompt event](Web-API-Window-beforeinstallprompt_event--e4d69a52ff.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Progressive web apps](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) · [Making PWAs installable](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getInstalledRelatedApps) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/getinstalledrelatedapps/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/getinstalledrelatedapps/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.getInstalledRelatedApps`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getInstalledRelatedApps)*[secure context required]*

The **`getInstalledRelatedApps()`** method returns a promise that resolves with an array of objects representing any related platform-specific apps or [Progressive Web Apps](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) that the user has installed. This could be used for content personalization such as removing "install our app" banners from the web app if the platform-specific app and/or PWA is already installed.

> [!NOTE]
> This method must be invoked in a top-level [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md), that is, not embedded in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).

## Description

`getInstalledRelatedApps()` can be used to check for the installation of Universal Windows Platform (UWP) apps, Android apps, and PWAs that are related to the web app calling this method.

To associate the invoking web app with a platform-specific app or PWA, two things must be done:

1. The invoking web app must be specified in the [`related_applications`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-related_applications--643eed1520.md) member of its [manifest file](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md).
2. The platform-specific app or PWA must have its relationship with the invoking app defined.

Defining the relationship is done in a different way depending on the type of app:

- An Android app does this via the [Digital Asset Links system](https://developers.google.com/digital-asset-links/v1/getting-started).
- A Windows UWP app does this via [URI Handlers](https://learn.microsoft.com/en-us/windows/apps/develop/launch/web-to-app-linking).
- A PWA does this via:
  - A self-defining entry inside its own `related_applications` manifest member, specifying the `platform` and `id` properties, in the case of a PWA checking in the same scope if it is installed on the underlying platform.
  - An `assetlinks.json` file in its [`/.well-known/`](https://datatracker.ietf.org/doc/html/rfc5785) directory in the case of an app outside the scope of the PWA checking whether it is installed on Android.

See [Is your app installed? getInstalledRelatedApps() will tell you!](https://developer.chrome.com/docs/capabilities/get-installed-related-apps) for more details on how to handle each one of these cases.

> [!NOTE]
> Most supporting browsers provide their own install UI when an installable PWA is detected, which won't appear if it is already installed — see [Making PWAs installable > Installation from the web](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md). This can be suppressed using the [beforeinstallprompt](Web-API-Window-beforeinstallprompt_event--e4d69a52ff.md) event, which could also be combined with `getInstalledRelatedApps()` to suppress it based on a platform-specific app being available. See [Trigger installation from your PWA](../web-progressive_web_apps/Web-Progressive_web_apps-How_to-Trigger_install_prompt--4b9842011f.md) for further useful information.

## Syntax

```js-nolint
getInstalledRelatedApps()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an array of objects representing any installed related apps. Each object can contain the following properties:

- `id` *[optional]*
  - : A string representing the ID used to represent the application on the specified platform. The exact form of the string will vary by platform.
- `platform`
  - : A string representing the [platform](https://github.com/w3c/manifest/wiki/Platforms) (ecosystem or operating system) the related app is associated with. This can be:
    - `"chrome_web_store"`: A [Google Chrome Web Store](https://chromewebstore.google.com/) app.
    - `"play"`: A [Google Play Store](https://play.google.com/store/games) app.
    - `"chromeos_play"`: A [ChromeOS Play](https://support.google.com/googleplay/answer/7021273) app.
    - `"webapp"`: A [Progressive Web App](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md).
    - `"windows"`: A [Windows Store](https://apps.microsoft.com/?rtc=1&hl=en-US&gl=US) app.
    - `"f-droid"`: An [F-Droid](https://f-droid.org/) app.
    - `"amazon"`: An [Amazon App Store](https://www.amazon.com/gp/browse.html?node=2350149011) app.
- `url` *[optional]*
  - : A string representing the URL associated with the app. This is usually where you can read information about it and install it.
- `version` *[optional]*
  - : A string representing the related app's version.

The related app information must have been previously specified in the [`related_applications`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-related_applications--643eed1520.md) member of the invoking web app's [manifest file](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The method was not invoked in a top-level browsing context.

## Examples

```js
const relatedApps = await navigator.getInstalledRelatedApps();

// Dump all the returned related apps into a table in the console
console.table(relatedApps);

// Search for a specific installed platform-specific app
const psApp = relatedApps.find((app) => app.id === "com.example.myapp");

if (psApp && doesVersionSendPushMessages(psApp.version)) {
  // There's an installed platform-specific app that handles sending push messages
  // No need to handle this via the web app
  return;
}
```

> [!NOTE]
> In this example, `doesVersionSendPushMessages()` is a theoretical developer-defined function; it is not provided by the browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getInstalledRelatedApps)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getInstalledRelatedApps)

## See also

- [Is your app installed? getInstalledRelatedApps() will tell you!](https://developer.chrome.com/docs/capabilities/get-installed-related-apps)
