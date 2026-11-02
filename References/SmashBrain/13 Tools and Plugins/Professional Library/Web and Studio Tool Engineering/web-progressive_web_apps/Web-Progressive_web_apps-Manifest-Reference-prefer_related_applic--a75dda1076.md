---
title: MDN — prefer_related_applications
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/prefer_related_applications
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee3114b7a16f70aa0d3c4dfc867c5909eeac0a545917a681408cd521c46b3c48
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
upstream_status:
- experimental
---

# MDN — prefer_related_applications

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Making PWAs installable](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md) · [related_applications](Web-Progressive_web_apps-Manifest-Reference-related_applications--643eed1520.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/prefer_related_applications) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/prefer_related_applications/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/prefer_related_applications/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- browser-compat: `manifests.webapp.prefer_related_applications`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/prefer_related_applications)

The `prefer_related_applications` manifest member is used to provide a hint to browsers whether to prefer installing native applications specified in the [`related_applications`](Web-Progressive_web_apps-Manifest-Reference-related_applications--643eed1520.md) manifest member over your web application.

## Syntax

```json-nolint
/* Boolean values */
"prefer_related_applications": true
"prefer_related_applications": false
```

### Values

- `prefer_related_applications`
  - : A boolean value:
    - If set to `true`, browsers may prompt users to install one of the applications listed in [`related_applications`](Web-Progressive_web_apps-Manifest-Reference-related_applications--643eed1520.md) instead of your web app.
    - If set to `false` or omitted, browsers will prefer to install your web app over related native applications.
      > [!NOTE]
      > For Chromium-based browsers, `prefer_related_applications` should be set to `false` or omitted to make your web app installable.

## Examples

### Specifying preference for installing your web app

Consider a scenario where you have both a web app and native apps for your product available on Google Play Store and Windows Store. If you want to offer related native apps as options but prefer users to install your web app, you can set it up in your manifest file as shown below. Browsers will promote your web app for installation. The native apps will still be available as alternatives.

```json
{
  "prefer_related_applications": false,
  "related_applications": [
    {
      "platform": "play",
      "id": "com.example.hiking-app"
    },
    {
      "platform": "windows",
      "url": "https://apps.microsoft.com/detail/9nqx6sv74srz"
    }
  ]
}
```

### Specifying preference for installing the related native app

To encourage users to install your native Android hiking app from Google Play Store in preference to the web app, you can configure your web app's manifest file as shown below.

```json
{
  "prefer_related_applications": true,
  "related_applications": [
    {
      "platform": "play",
      "id": "com.example.hiking-app"
    }
  ]
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/prefer_related_applications)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/prefer_related_applications)

## See also

- [`related_applications`](Web-Progressive_web_apps-Manifest-Reference-related_applications--643eed1520.md) manifest member
- [The web app manifest](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md) for making your web app installable
