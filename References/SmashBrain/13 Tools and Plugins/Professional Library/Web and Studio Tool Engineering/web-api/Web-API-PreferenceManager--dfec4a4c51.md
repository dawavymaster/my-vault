---
title: MDN — PreferenceManager
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f143b1344f0d5371ad866d42bd0b52204e50d561790ac806297c79b1c08badf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
upstream_status:
- experimental
---

# MDN — PreferenceManager

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [`prefers-color-scheme` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`prefers-contrast` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md) · [`prefers-reduced-data` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-data--7c45c2b70e.md) · [`prefers-reduced-motion` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) · [`prefers-reduced-transparency` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/preferencemanager/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/preferencemanager/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PreferenceManager`
- spec-urls: `https://drafts.csswg.org/mediaqueries-5/#preference-manager`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager)*[secure context required]*

The **`PreferenceManager`** interface of the [User Preferences API](https://developer.mozilla.org/en-US/docs/Web/API/User_Preferences_API) provides access to [PreferenceObject](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceObject) objects used to query and modify user preferences.

The `PreferenceManager` for the current document can be accessed via the [Navigator.preferences](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/preferences) property.

The `PreferenceManager` interface inherits from [EventTarget](Web-API-EventTarget--2559768534.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager)

## Instance properties

- [PreferenceManager.colorScheme](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager/colorScheme) *[read-only]* *[experimental]*
  - : A [PreferenceObject](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceObject) used to override the user's preference for the [color scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) of the site.
- [PreferenceManager.contrast](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager/contrast) *[read-only]* *[experimental]*
  - : A [PreferenceObject](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceObject) used to override the user's preference for the [contrast](../web-css/Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md) of the site.
- [PreferenceManager.reducedMotion](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager/reducedMotion) *[read-only]* *[experimental]*
  - : A [PreferenceObject](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceObject) used to override the user's preference for the [reduced motion](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) of the site.
- [PreferenceManager.reducedTransparency](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager/reducedTransparency) *[read-only]* *[experimental]*
  - : A [PreferenceObject](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceObject) used to override the user's preference for the [reduced transparency](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md) of the site.
- [PreferenceManager.reducedData](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager/reducedData) *[read-only]* *[experimental]*
  - : A [PreferenceObject](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceObject) used to override the user's preference for the [reduced data](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-data--7c45c2b70e.md) of the site.

## Examples

### Basic usage

This example demonstrates how to query the user's preferred color scheme.

```js
if (navigator.preferences.colorScheme.value === "dark") {
  // The user prefers a dark color scheme.
} else {
  // The user prefers a light color scheme.
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PreferenceManager)
