---
title: 'MDN — Navigator: platform property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/platform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe2e1fadcf78354e3a45539cdc5109d38bf398495b11d5cfdb18ad8561eb59fc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 261
---

# MDN — Navigator: platform property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Implementing feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Navigator: userAgent property](Web-API-Navigator-userAgent--c418a9130d.md) · [Browser detection using the user agent string (UA sniffing)](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md) · [User-Agent reduction](../web-http/Web-HTTP-Guides-User-agent_reduction--18ed464afe.md) · [User-Agent header](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/platform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/platform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/platform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.platform`

## Reference text

The **`platform`** property read-only property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns a string identifying the platform on which the user's browser is running.

## Value

A string indicating a platform, for example:

- `"MacIntel"`
- `"Win32"`
- `"Linux x86_64"`

> [!NOTE]
> On Windows, modern browsers return `"Win32"` even if running on a 64-bit version of Windows.

## Description

The `platform` property indicates the platform/OS the browser is running on.

Theoretically this information is useful for detecting the browser and serving code to work around browser-specific bugs or lack of feature support. However, this is **unreliable** and **is not recommended** for the reasons given in [User-Agent reduction](../web-http/Web-HTTP-Guides-User-agent_reduction--18ed464afe.md) and [Browser detection using the user agent](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md).

[Feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) is a much more reliable strategy.

## Examples

### Determining the modifier key for the user's platform

One case where `navigator.platform` can be useful is when you need to show users advice about whether the modifier key for keyboard shortcuts is the `⌘` command key (found on Apple systems) rather than the `Ctrl` control key (on non-Apple systems):

```js
const modifierKeyPrefix =
  navigator.platform.startsWith("Mac") || navigator.platform === "iPhone"
    ? "⌘" // command key
    : "Ctrl"; // control key
```

This code checks if `navigator.platform` starts with `"Mac"` or else is an exact match for `"iPhone"`, and then based on whether either of those is `true`, sets a `modifierKeyPrefix` variable to the appropriate modifier key for the user's platform. This could be used in a web UI to tell users which modifier key they need when using keyboard shortcuts.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/platform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/platform)

## See also

- [Navigator.userAgent](Web-API-Navigator-userAgent--c418a9130d.md)
- [User-agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) HTTP header
