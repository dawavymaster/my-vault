---
title: MDN — Application context
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Application_context
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 358193b202aa8c6016b9b399cbf70a388b711f35acf9b15ab0d042128b358842
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 299
---

# MDN — Application context

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Progressive web apps](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) · [Web application manifest](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md) · [scope](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) · [start_url](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-start_url--447ab9b3cc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Application_context) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/application_context/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/application_context/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Application context** refers to the top-level [browsing context](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) of a [web application](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md).
It determines how an app's browsing context, such as a tab or a window, is presented and behaves.

Web developers define the application context in the [web app's manifest file](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md).
They use the [`scope`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) member in the manifest to specify the set of URLs that are considered part of the application context and to which the manifest applies.

The manifest is applied after the application context is created but before navigation begins to either a start URL or a deep link.
A **start URL** is the initial page of the web app.
A **deep link** is a URL that directs users to a specific page within the web app, bypassing the home page.
The application context ensures that the app's defined behavior and presentation are maintained within its scope.

When an application context is created, browsers must immediately navigate to a start URL or a deep link.
This navigation replaces the current entry in the browsing history.
If the application context is created to navigate to a deep link, the browser navigates directly to that deep link; otherwise, it navigates to the start URL.

Note that the start URL is not necessarily the value of the [`start_url`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-start_url--447ab9b3cc.md) member in the manifest. Browsers may ignore the specified `start_url` or may allow users to change its value when adding the web app to their device's home screen or bookmarking it.

## See also

- [`scope`](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md)
- [Web app manifests](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md)
- [Progressive web apps (PWA)](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md)
