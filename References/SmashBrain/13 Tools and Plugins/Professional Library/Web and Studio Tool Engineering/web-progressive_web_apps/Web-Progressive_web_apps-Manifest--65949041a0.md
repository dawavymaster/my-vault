---
title: MDN — Web application manifest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a587862d45ed1c88059f2a4ae09f5b58c950f5a3773a5075fbc5c99dcca80a36
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 321
---

# MDN — Web application manifest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`<head>` HTML document metadata (header) element](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [Progressive web apps](Web-Progressive_web_apps--84dda2bff7.md) · [Making PWAs installable](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md) · [background_color](Web-Progressive_web_apps-Manifest-Reference-background_color--61a5f09e52.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `manifests.webapp`

## Reference text

A **web application manifest**, defined in the [Web Application Manifest](https://w3c.github.io/manifest/) specification, is a [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) text file that provides information about a web application.

The most common use for a web application manifest is to provide information that the browser needs to install a [progressive web app](Web-Progressive_web_apps--84dda2bff7.md) (PWA) on a device, such as the app's name and icon.

A web application manifest contains a single JSON object where the top-level keys are called _members_.

## Members

This section lists [reference pages for manifest members](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference) that are documented on MDN.
All members are optional in the specification, but some applications require some members to be present. For example, [PWAs must provide certain manifest members](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md).

[MDN ListSubpages — /en-US/docs/Web/Progressive_web_apps/Manifest/Reference](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest)

> [!NOTE]
> The `dir`, `lang`, and `iarc_rating_id` members are not implemented.

## Example manifest

```json
{
  "short_name": "MDN",
  "name": "MDN Web Docs",
  "icons": [
    {
      "src": "/favicon-192x192.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "/favicon-512x512.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ],
  "start_url": ".",
  "display": "standalone",
  "theme_color": "black",
  "background_color": "white"
}
```

## Deploying a manifest

Web app manifests are deployed in your HTML pages using a [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element in the [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) of a document:

```html
<link rel="manifest" href="manifest.json" />
```

The `.webmanifest` extension is specified in the [Media type registration](https://w3c.github.io/manifest/#media-type-registration) section of the specification (the response of the manifest file should return `Content-Type: application/manifest+json`). Browsers generally support manifests with other appropriate extensions like `.json` (`Content-Type: application/json`).

If the manifest requires credentials to fetch, the [`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute must be set to `use-credentials`, even if the manifest file is in the same origin as the current page.

```html
<link rel="manifest" href="/app.webmanifest" crossorigin="use-credentials" />
```

## Splash screens

In some browsers and operating systems, a splash screen is displayed when an installed PWA is launched. This splash screen is automatically generated and its appearance is defined by members in the web app manifest, specifically:

- [`name`](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md)
- [`background_color`](Web-Progressive_web_apps-Manifest-Reference-background_color--61a5f09e52.md)
- [`icons`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest)

## See also

- [Progressive Web Apps (PWAs)](Web-Progressive_web_apps--84dda2bff7.md)
