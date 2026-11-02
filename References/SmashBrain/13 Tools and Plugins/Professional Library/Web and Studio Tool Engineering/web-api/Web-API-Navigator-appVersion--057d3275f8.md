---
title: 'MDN — Navigator: appVersion property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/appVersion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2782bd5f408147fe652e2f49d5fe4f0538ac3de05cbe7a1b60e785c056522eae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — Navigator: appVersion property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Implementing feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Navigator: userAgent property](Web-API-Navigator-userAgent--c418a9130d.md) · [Browser detection using the user agent string (UA sniffing)](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md) · [User-Agent reduction](../web-http/Web-HTTP-Guides-User-agent_reduction--18ed464afe.md) · [User-Agent header](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/appVersion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/appversion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/appversion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.appVersion`

## Reference text

The **`Navigator.appVersion`** read-only property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns a string representing version information about the browser.

## Value

A string.

## Description

The `appVersion` property returns information indicating the browser version.

Note that the information returned varies significantly by browser. In some browsers, such as Chrome, this is nearly the same as the value returned by [Navigator.userAgent](Web-API-Navigator-userAgent--c418a9130d.md), with the `Mozilla/` prefix removed. For example:

```plain
5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36
```

In other browsers, such as Firefox, this is cut down to a short string that hints at the platform/OS. For example:

```plain
5.0 (Macintosh)
```

Theoretically this information is useful for detecting the browser and serving code to work around browser-specific bugs or lack of feature support. However, this is **unreliable** and **is not recommended** for the reasons given in [User-Agent reduction](../web-http/Web-HTTP-Guides-User-agent_reduction--18ed464afe.md) and [Browser detection using the user agent](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md).

[Feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) is a much more reliable strategy.

## Examples

```js
console.log(navigator.appVersion);
// On Chrome, logs something like "5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36" (reduced UA string)

// On Firefox, logs something like "5.0 (Macintosh)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/appVersion)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/appVersion)

## See also

- [Navigator.userAgent](Web-API-Navigator-userAgent--c418a9130d.md)
- [User-agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) HTTP header
