---
title: 'MDN — Navigator: userAgent property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 155f86bf441fe6673de9cdde61b39b86b7105db9a932c04d84122c79218a0bc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — Navigator: userAgent property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [Implementing feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Navigator: appVersion property](Web-API-Navigator-appVersion--057d3275f8.md) · [Navigator: platform property](Web-API-Navigator-platform--c924984338.md) · [Browser detection using the user agent string (UA sniffing)](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/useragent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/useragent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.userAgent`

## Reference text

The **`Navigator.userAgent`** read-only property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns the `User-Agent` (UA) string for the current browser.

## Value

A string.

## Description

The `userAgent` property provides the current browser's UA string. The UA string is built on a formal structure, which can be decomposed into several pieces of information.

The browser also provides the UA string via the [User-Agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) HTTP header. Parts of this information are also available in [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) headers such as [User-Agent client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) and other related API features such as [Navigator.appVersion](Web-API-Navigator-appVersion--057d3275f8.md) and [Navigator.platform](Web-API-Navigator-platform--c924984338.md).

Theoretically this information is useful for detecting the browser and serving code to work around browser-specific bugs or lack of feature support. However, this is **unreliable** and **is not recommended** for the reasons given in [User-Agent reduction](../web-http/Web-HTTP-Guides-User-agent_reduction--18ed464afe.md) and [Browser detection using the user agent](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md).

[Feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) is a much more reliable strategy.

## Examples

```js
console.log(navigator.userAgent);
// On Chrome on macOS, logs something like "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36" (reduced UA string)

// On Firefox on Windows, logs something like "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgent)

## See also

- [User-Agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) HTTP header
