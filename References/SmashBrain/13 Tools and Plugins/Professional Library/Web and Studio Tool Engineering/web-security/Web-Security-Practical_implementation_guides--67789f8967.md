---
title: MDN — Practical security implementation guides
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: daa770c1346f9e37d64643809540102c0345f8c9a68992cd88fb8e210b3dade5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 805
---

# MDN — Practical security implementation guides

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) · [Security](Web-Security--9f10cefc0d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Users frequently input sensitive data on websites, such as names, addresses, passwords, and banking details. As a web developer, it's crucial to protect this information from bad actors who use a wide range of exploits to steal such information and use it for personal gain. The focus of [web security](Web-Security--9f10cefc0d.md) is to help you protect your website against these exploits and secure your users' sensitive data.

This page lists guides that summarize some best practices for implementing security features on websites. While these guides do not cover all possible security scenarios and cannot guarantee complete security of your website, following the information and best practices in these guides will make your sites significantly more secure.

## HTTP security fundamentals

The guides in this section summarize best practices for implementing HTTP headers correctly to mitigate security issues, and are directly related to the [HTTP Observatory](https://developer.mozilla.org/en-US/observatory) tool.

Observatory performs security audits on a website and provides a grade and score along with recommendations for fixing the security issues it finds. These guides explain how to resolve issues surfaced by the HTTP Observatory tests: the tool links to the relevant guide for each issue, helping guide you towards an effective resolution. Interestingly, Mozilla's internal developer teams use this guidance when implementing websites to ensure that security best practices are applied.

The guides in the table below are listed in the order that we recommend implementing the security features they describe. This order is based on a combination of each feature's security impact and the ease of its implementation from both operational and developmental perspectives. The table provides information about each feature's impact, difficulty of implementation, whether or not it is required, and a brief description.

| Guide                                                                                                                                  | Impact  | Difficulty | Required | Description                                                                                                                                                                                                                                                                   |
| -------------------------------------------------------------------------------------------------------------------------------------- | ------- | ---------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [TLS configuration](Web-Security-Practical_implementation_guides-TLS--1fe2af6893.md)                                    | Medium  | Medium     | Yes      | Use the most secure [Transport Layer Security](../glossary/Glossary-TLS--e0a20952b0.md) (TLS) configuration available for your user base.                                                                                                                                                    |
| TLS: [Resource loading](Web-Security-Practical_implementation_guides-TLS--1fe2af6893.md)                                 | Maximum | Low        | Yes      | Load both passive and active resources via HTTPS.                                                                                                                                                                                                                             |
| TLS: [HTTP redirection](Web-Security-Practical_implementation_guides-TLS--1fe2af6893.md)                                 | Maximum | Low        | Yes      | Websites must redirect to HTTPS; API endpoints should disable HTTP entirely.                                                                                                                                                                                                  |
| TLS: [HSTS implementation](Web-Security-Practical_implementation_guides-TLS--1fe2af6893.md) | High    | Low        | Yes      | Notify user agents to connect to sites only over HTTPS, even if the original scheme chosen was HTTP, by using HTTP Strict transport security (HSTS).                                                                                                                          |
| [Clickjacking prevention](Web-Security-Attacks-Clickjacking--bee057a65d.md)                                                               | High    | Low        | Yes      | Control how your site may be framed within an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) to prevent [clickjacking](Web-Security-Attacks-Clickjacking--bee057a65d.md).                                                                                                                             |
| [CSRF prevention](Web-Security-Attacks-CSRF--1e41b0dd19.md)                                                                               | High    | Unknown    | Varies   | Protect against [Cross-site request forgery](../glossary/Glossary-CSRF--b408b798ab.md) (CSRF) attacks.                                                                                                                                                                                       |
| [Secure cookie configuration](Web-Security-Practical_implementation_guides-Cookies--af5baba8f1.md)                                        | High    | Medium     | Yes      | Set all cookies as restrictively as possible.                                                                                                                                                                                                                                 |
| [CORP implementation](Web-Security-Practical_implementation_guides-CORP--9c3d4b0c80.md)                                                   | High    | Medium     | Yes      | Protect against speculative side-channel attacks by using Cross-Origin Resource Policy (CORP).                                                                                                                                                                                |
| [MIME type verification](Web-Security-Practical_implementation_guides-MIME_types--69d8c097b1.md)                                          | Low     | Low        | No       | Verify that all your websites are setting the proper [MIME types](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) for all resources.                                                                                                                                                          |
| [CSP implementation](Web-Security-Practical_implementation_guides-CSP--6a99a4e6ad.md)                                                     | High    | High       | Yes      | Provide fine-grained control over the code that can be loaded on a site and what it is allowed to do with a [Content Security Policy](https://developer.mozilla.org/en-US/docs/Glossary/CSP) (CSP), thereby mitigating Cross-site scripting ([XSS](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting)) vulnerabilities. |
| [CORS configuration](Web-Security-Practical_implementation_guides-CORS--193524dac6.md)                                                    | High    | Low        | Yes      | Define the non-same origins that are allowed to access the content of pages and have resources loaded from them by using [Cross-Origin Resource Sharing](../glossary/Glossary-CORS--da176def7b.md) (CORS).                                                                                   |
| [Referrer policy configuration](Web-Security-Practical_implementation_guides-Referrer_policy--009b224f90.md)                              | Low     | Low        | Yes      | Improve privacy for users and prevent leaking of internal URLs via the [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header.                                                                                                                                                                      |
| [robots.txt configuration](Web-Security-Practical_implementation_guides-Robots_txt--5b3f86dae3.md)                                        | Low     | Low        | No       | Tell robots (such as search engine indexers) how to behave by instructing them not to crawl certain paths on the website.                                                                                                                                                     |
| [SRI implementation](Web-Security-Practical_implementation_guides-SRI--3bb43b28d9.md)                                                     | Low     | Low        | No       | Verify that fetched resources (for example, from a CDN) are delivered without unexpected manipulation by using [Subresource Integrity](https://developer.mozilla.org/en-US/docs/Glossary/SRI) (SRI).                                                                                                       |

## User information security

- [How to turn off form autocompletion](Web-Security-Practical_implementation_guides-Turning_off_form_aut--3a185f1283.md)
  - : Form fields support autocompletion; that is, their values can be remembered and automatically filled out next time a user visits your site. For certain types of data, you may wish to disable this feature; this article explains how.

## See also

- [Open Web Application Security Project (OWASP): Cheatsheet series](https://cheatsheetseries.owasp.org/)
- [OWASP: Attacks](https://community.owasp.org/attacks/)
