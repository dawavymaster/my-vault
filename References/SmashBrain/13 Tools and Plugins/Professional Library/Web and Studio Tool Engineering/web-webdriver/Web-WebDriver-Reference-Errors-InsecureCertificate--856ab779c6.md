---
title: MDN — `insecure certificate` error code
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InsecureCertificate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 732a30453e483a538510856bddf7ee792b14718acd9c90cd1bb3e37e67eca3ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — `insecure certificate` error code

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [WebDriver capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) · [WebDriver errors](Web-WebDriver-Reference-Errors--112af2c514.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InsecureCertificate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/insecurecertificate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/insecurecertificate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-error`

## Reference text

The **insecure certificate** error is a [WebDriver error](Web-WebDriver-Reference-Errors--112af2c514.md) that occurs when the remotely controlled browser hits a certificate warning of any kind. This is usually the result of [navigating](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/NavigateTo) to a website with an expired or invalid [TLS certificate](../glossary/Glossary-TLS--e0a20952b0.md). Examples of invalid certificates include self-signed, revoked, and cryptographically insecure certificates.

Web browsers prevent and block traffic to domains with broken certificates since the communication with the server would be compromised. It is strongly recommended to fix the certificate situation instead of disabling certificate checks, even in test environments.

WebDriver does offer an [`acceptInsecureCerts` capability](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/acceptInsecureCerts) for disabling certificate checks for the length of the session's duration, but it is important to emphasize that its use is highly discouraged and that using it is widely considered a weakness of the test environment.

## Example

This is what will happen when navigating to a domain that has a self-signed TLS certificate using the Python client:

```python
from selenium import webdriver
from selenium.common import exceptions

session = webdriver.Firefox()
try:
    session.get("https://self-signed.badssl.com/")
except exceptions.InsecureCertificateException as e:
    print("Hit insecure cert on {}".format(session.current_url))
```

Output:

```plain
Hit an insecure cert on https://self-signed.badssl.com/
```

## See also

- [Navigate To](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/NavigateTo) command
- [Capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md)
- [badssl.com](https://badssl.com/)
