---
title: MDN — `invalid cookie domain` error code
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidCookieDomain
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 90fd33607cb94fa09e2125d8b743183db7c1fe1a7db38d9910d53f34ada58a4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — `invalid cookie domain` error code

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) · [Domain](../glossary/Glossary-Domain--4aea22d6a5.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Add Cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md) · [Delete All Cookies](Web-WebDriver-Reference-Classic-Commands-DeleteAllCookies--b85801120c.md) · [Delete Cookie](Web-WebDriver-Reference-Classic-Commands-DeleteCookie--e22bb294b4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidCookieDomain) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/invalidcookiedomain/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/invalidcookiedomain/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-error`

## Reference text

The **invalid cookie domain** error is a [WebDriver error](Web-WebDriver-Reference-Errors--112af2c514.md) that occurs when an illegal attempt was made to set a [cookie](https://developer.mozilla.org/en-US/docs/Glossary/Cookie) under a different [domain](../glossary/Glossary-Domain--4aea22d6a5.md) than that of the current document.

In WebDriver it is not permissible to set cookies for other domains than the domain of the [current browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md)'s [document](../web-api/Web-API-Document--50ea3a2869.md)'s domain.

This error will also happen if the document is _cookie-averse_, that is if the document is not loaded via `http://`, `https://`, or `ftp://`.

## Example

### Other domains

If the current domain were to be `example.com`, it would not be possible to [add a cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md) for the domain `example.org`:

```python
from selenium import webdriver
from selenium.common import exceptions

session = webdriver.Firefox()
session.get("https://example.com/")
try:
    cookie = {"name": "foo",
              "value": "bar",
              "domain": "example.org"}
    session.add_cookie(cookie)
except exceptions.InvalidCookieDomainException as e:
    print(e.message)
```

Output:

```plain
InvalidCookieDomainException: https://example.org/
```

### Cookie-averse documents

This error may also occur when you visit a cookie-averse document, such as a file on your local disk:

```python
from selenium import webdriver
from selenium.common import exceptions

session = webdriver.Firefox()
session.get("file:///home/jdoe/document.html")
try:
    foo_cookie = {"name": "foo", "value": "bar"}
    session.add_cookie(foo_cookie)
except exceptions.InvalidCookieDomainException as e:
    print(e.message)
```

Output:

```plain
InvalidCookieDomainException: Document is cookie-averse
```

## See also

- [List of WebDriver errors](Web-WebDriver-Reference-Errors--112af2c514.md)
- Relevant WebDriver commands:
  - [Add Cookie](Web-WebDriver-Reference-Classic-Commands-AddCookie--e3271c52bc.md)
  - [Delete Cookie](Web-WebDriver-Reference-Classic-Commands-DeleteCookie--e22bb294b4.md)
  - [Delete All Cookies](Web-WebDriver-Reference-Classic-Commands-DeleteAllCookies--b85801120c.md)
  - [Get All Cookies](Web-WebDriver-Reference-Classic-Commands-GetAllCookies--45e6512661.md)
  - [Get Named Cookie](Web-WebDriver-Reference-Classic-Commands-GetNamedCookie--70adef74fb.md)
