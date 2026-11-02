---
title: MDN — User agent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/User_agent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2c9630b1fcb1db7740b3b43b536d0e69c3b24e97d68172042e04a48c1100aa8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — User agent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](Glossary-HTTP--6db631c8fe.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Navigator: userAgent property](../web-api/Web-API-Navigator-userAgent--c418a9130d.md) · [Browser detection using the user agent string (UA sniffing)](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md) · [User-Agent header](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/User_agent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/user_agent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/user_agent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A user agent is a computer program representing a person, for example, a [browser](https://developer.mozilla.org/en-US/docs/Glossary/Browser) in a [Web](https://developer.mozilla.org/en-US/docs/Glossary/World%20Wide%20Web) context.

Besides a browser, a user agent could be a bot scraping webpages, a download manager, or another app accessing the Web. Along with each request they make to the server, browsers include a self-identifying [User-Agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) [HTTP](Glossary-HTTP--6db631c8fe.md) header called a user agent (UA) string. This string often identifies the browser, its version number, and its host operating system.

Spam bots, download managers, and some browsers often send a fake UA string to announce themselves as a different client. This is known as _user agent spoofing_.

The user agent string can be accessed with [JavaScript](Glossary-JavaScript--f7bd363848.md) on the client side using the [navigator.userAgent](../web-api/Web-API-Navigator-userAgent--c418a9130d.md) property.

A typical user agent string looks like this: `"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0"`.

## See also

- [User agent](https://en.wikipedia.org/wiki/User_agent) on Wikipedia
- [navigator.userAgent](../web-api/Web-API-Navigator-userAgent--c418a9130d.md)
- [Browser detection using the user agent](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md)
- [RFC 2616](https://www.rfc-editor.org/rfc/rfc2616.html): The `User-Agent` header
- Related glossary terms:
  - [Browser](https://developer.mozilla.org/en-US/docs/Glossary/Browser)
- HTTP Headers
  - [User-agent](../web-http/Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)
