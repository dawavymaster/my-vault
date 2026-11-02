---
title: 'MDN — WorkerNavigator: userAgent property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/userAgent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 36fb3a2cf6509b9370d7afff012d655c12d23ab6e732c9a249c833d5ba311f8a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — WorkerNavigator: userAgent property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) · [User-Agent header](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/userAgent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workernavigator/useragent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workernavigator/useragent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.WorkerNavigator.userAgent`

## Reference text

*[worker availability: see upstream page]*

The **`WorkerNavigator.userAgent`** read-only property returns the
user agent string for the current browser.

> [!NOTE]
> The specification asks browsers to provide as little information via this field as
> possible. Never assume that the value of this property will stay the same in future
> versions of the same browser. Try not to use it at all, or only for current and past
> versions of a browser. New browsers may start using the same UA, or part of it, as an
> older browser: you really have no guarantee that the browser agent is indeed the one
> advertised by this property.
>
> Also keep in mind that users of a browser can change the value of this field if they
> want (UA spoofing).

Browser identification based on detecting the user agent string is
**unreliable** and **is not recommended**, as the user agent
string is user configurable. For example:

- In Firefox, you can change the preference `general.useragent.override` in
  `about:config`. Some Firefox extensions do that; however, this only changes
  the HTTP header that gets sent, and doesn't affect browser detection performed by
  JavaScript code.
- Opera 6+ allows users to set the browser identification string via a menu.

## Value

A string specifying the complete user agent string the browser
provides both in [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) headers and in response to this and other related
methods on the [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) object.

The user agent string is built on a formal structure which can be decomposed into
several pieces of info. Each of these pieces of info comes from other navigator
properties which are also settable by the user. Gecko-based browsers comply with the
following general structure:

```plain
userAgent = appCodeName/appVersion number (Platform; Security; OS-or-CPU;
Localization; rv: revision-version-number) product/productSub
Application-Name Application-Name-version
```

## Examples

```js
alert(navigator.userAgent);
// alerts "Mozilla/5.0 (Windows; U; Win98; en-US; rv:0.9.2) Gecko/20010725 Netscape6/6.1"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/userAgent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/userAgent)

## See also

- [User-Agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) HTTP header
