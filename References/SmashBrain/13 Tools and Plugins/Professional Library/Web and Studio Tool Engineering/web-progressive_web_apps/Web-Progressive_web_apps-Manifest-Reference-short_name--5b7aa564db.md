---
title: MDN — short_name
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/short_name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ddf6453766c271cb46ca1f4c111eddd5f800045292d2fbe8726981c59589b1d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — short_name

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Making PWAs installable](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md) · [name](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/short_name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/short_name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/short_name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- browser-compat: `manifests.webapp.short_name`

## Reference text

The `short_name` manifest member is used to specify a short name for your web application, which may be used when the full [`name`](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md) is too long for the available space.

## Syntax

```json-nolint
/* Short names of web apps */
"short_name": "TaskPlanner"
"short_name": "RecipePantry"
```

### Values

- `short_name`
  - : A string that specifies a short version of your web app's [`name`](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md).

## Description

Browsers may use `short_name` in place of [`name`](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md) when there is insufficient space to display the full name, such as on a device's home screen, in the application switcher, or in other space-constrained contexts.

Keep the following points in mind when selecting a short name for your web app:

- It should be a concise version of your app's `name`.
- While aiming for brevity, it should still be recognizable and meaningful.
- Consider how it will appear in space-constrained contexts.
- Follow the same guidelines for cultural sensitivity and trademark as for `name`.

## Examples

### Adding a short name for your web app

Consider a web app that helps users plan and log their hiking adventures. The `name` has been defined as `Trail Navigator`. A `short_name` can be added to the manifest as follows:

```json
{
  "name": "Trail Navigator",
  "short_name": "TrailNav"
}
```

The app's shorter name `TrailNav` is concise and is suitable for limited space contexts. It maintains a connection to the app's full name and is easy to remember.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/short_name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/short_name)

## See also

- [`name`](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md) manifest member
- [The web app manifest](Web-Progressive_web_apps-Guides-Making_PWAs_installable--13af95b3f7.md) for making your web app installable
