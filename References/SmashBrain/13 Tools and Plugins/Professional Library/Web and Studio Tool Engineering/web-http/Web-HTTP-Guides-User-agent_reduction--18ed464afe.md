---
title: MDN — User-Agent reduction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/User-agent_reduction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 763fb35d03d93e982cd7e9003ffe990a1e78e75eed66eec77dd1bc057de7374b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 847
---

# MDN — User-Agent reduction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Progressive enhancement](../glossary/Glossary-Progressive_Enhancement--1748ade59a.md) · [Implementing feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) · [Navigator: appVersion property](../web-api/Web-API-Navigator-appVersion--057d3275f8.md) · [Navigator: platform property](../web-api/Web-API-Navigator-platform--c924984338.md) · [Navigator: userAgent property](../web-api/Web-API-Navigator-userAgent--c418a9130d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/User-agent_reduction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/user-agent_reduction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/user-agent_reduction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**User-Agent reduction** is a broadly accepted browser initiative to reduce the amount of privacy-sensitive information provided in user agent (UA) strings.

This article shows the differences in UA strings as a result of User-Agent reduction, and explains how you can access both redacted and additional UA information when needed.

## Background

The user agent (UA) string — available in the [User-Agent](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) HTTP header and in related API features such as [Navigator.userAgent](../web-api/Web-API-Navigator-userAgent--c418a9130d.md), [Navigator.appVersion](../web-api/Web-API-Navigator-appVersion--057d3275f8.md), and [Navigator.platform](../web-api/Web-API-Navigator-platform--c924984338.md) — allows servers and network peers identify the application, operating system, vendor, and/or version of the requesting [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).

### Browser detection

Theoretically the UA string is useful for detecting the browser and serving code to work around browser-specific bugs or lack of feature support. However, this is **unreliable** and **is not recommended**:

- Future browsers will fix bugs and add support for new features, so your browser detection code will need to be regularly updated to avoid locking out browsers that do actually support the features you are testing for. [Feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md) is a much more reliable strategy.
- You really have no guarantee that the user agent advertised by this property is really the one your site is loaded in. Browser vendors can basically do what they like with the UA string, and historically would return fake values from such properties in order not to be locked out of some websites.
- Some browsers enable users to change the value of this field if they want (**UA spoofing**).

The following are much more reliable strategies for working around bugs and differing browser support:

- [Feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md): Detecting support for a feature, rather than the browser version.
- [Progressive enhancement](../glossary/Glossary-Progressive_Enhancement--1748ade59a.md): Providing a baseline of essential content and functionality to as many users as possible, while delivering the best possible experience to browsers that can run all the required code.

Also see [Browser detection using the user agent](Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md) for more information on why serving different content to different browsers is usually a bad idea.

### Privacy concerns

In addition, the information exposed in the UA string has historically raised [privacy](../web-privacy/Web-Privacy--0ba38ab3ea.md) concerns — it can be used to identify a particular user agent, and can therefore be used for [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md).

To mitigate such concerns, [supporting browsers](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) implement user-agent reduction, which updates the `User-agent` header and related API features to provide a reduced set of information.

## UA string changes after reduction

In [supporting browsers](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md), User-Agent reduction removes three pieces of information from the UA string — the exact platform/OS version, device model, and minor browser version.

Let's look at an example so you can see what this looks like. Whereas previously the UA string for Chrome running on Android might have looked like this:

```plain
Mozilla/5.0 (Linux; Android 16; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.12.45 Mobile Safari/537.36
```

After the User-Agent reduction update, it now looks like this:

```plain
Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36
```

The below sections provide more detail about each of the US string changes.

### Platform/OS version and device model

The platform version and device model are always represented by fixed values:

- `Android 10; K` on Android.
- `Macintosh; Intel Mac OS X 10_15_7` on macOS.
- `Windows NT 10.0; Win64; x64` on Windows.
- `X11; CrOS x86_64 14541.0.0` on ChromeOS.
- `X11; Linux x86_64` on Linux.

### Minor browser version

The major browser version number shows correctly, but the minor version numbers are always shown as zeros — `0.0.0`.

## Requesting UA information via client hints

You may still have code that relies on detailed UA string data, which can't be converted to use feature detection or progressive enhancement. Examples include fine-grained logging, fraud prevention measures, or a software help site that serves different content based on the user's device type.

If this is the case, you can still access detailed UA string data via [`Sec-CH-UA-*`](Web-HTTP-Reference-Headers--37f11ec82c.md) headers (also known as **User-Agent client hints**). The headers provide a safer, more privacy-preserving way to send such information because servers have to opt in to the pieces of information they want, rather it being sent all the time through the `User-Agent` string. It also provides access to a wider selection of information.

For more information, see [User-Agent client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md).

## Accessing client hints via JavaScript

The [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md) allows you to access client-hint information via JavaScript. The [Navigator.userAgentData](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgentData) property provides access to the [NavigatorUAData](../web-api/Web-API-NavigatorUAData--38e4a775f9.md) object, which contains properties representing the low-entropy client hints.

To access high-entropy hints like `Sec-CH-UA-Model` and `Sec-CH-UA-Form-Factors`, you need to use the [NavigatorUAData.getHighEntropyValues()](../web-api/Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) method.

For more information, see the [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md).

## See also

- [User-Agent](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)
- [Navigator.userAgent](../web-api/Web-API-Navigator-userAgent--c418a9130d.md), [Navigator.appVersion](../web-api/Web-API-Navigator-appVersion--057d3275f8.md), and [Navigator.platform](../web-api/Web-API-Navigator-platform--c924984338.md)
- [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)
- [Implementing feature detection](../learn_web_development/Learn_web_development-Extensions-Testing-Feature_detection--da6a160c6d.md)
- [https://developer.chrome.com/docs/privacy-security/user-agent-client-hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) on developer.chrome.com (2020)
