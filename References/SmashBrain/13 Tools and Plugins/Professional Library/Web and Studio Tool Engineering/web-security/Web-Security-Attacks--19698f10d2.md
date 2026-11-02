---
title: MDN — Attacks
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7393472a10e7d8914fe79461f15f2c93565fe03dc14a142ccecb65f351edb864
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 655
---

# MDN — Attacks

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Cross-site request forgery (CSRF)](Web-Security-Attacks-CSRF--1e41b0dd19.md) · [Clickjacking](Web-Security-Attacks-Clickjacking--bee057a65d.md) · [Insecure Direct Object Reference (IDOR)](Web-Security-Attacks-IDOR--5ea4dc1801.md) · [Manipulator in the Middle (MITM)](Web-Security-Attacks-MITM--27dd614a85.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

In web security, an attack is a specific method an attacker uses to achieve their goal. For example, if their goal is to steal a user's data, a cross-site scripting (XSS) attack is one method they might use. A given attack may be countered by one or more mitigations: for example, XSS might be countered by properly sanitizing data and implementing a [content security policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md).

This page links to pages explaining how some common attacks work, and how they can be mitigated.

- [Clickjacking](Web-Security-Attacks-Clickjacking--bee057a65d.md)
  - : In a clickjacking attack, an attacker creates a decoy site which embeds the target site inside an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element. It hides the `<iframe>`, and overlays some decoy elements on top of it. When the user interacts with these decoy elements, they are inadvertently interacting with the target site, and may be tricked into performing actions with the target site which they did not intend.
- [Cross-site request forgery (CSRF)](Web-Security-Attacks-CSRF--1e41b0dd19.md)
  - : In a cross-site request forgery (CSRF) attack, an attacker tricks the user or the browser into making an HTTP request to the target site from a malicious site. The request includes the user's credentials and causes the server to carry out some harmful action, thinking that the user intended it.
- [Cross-site leaks (XS-Leaks)](Web-Security-Attacks-XS-Leaks--a56566c2ba.md)
  - : Cross-site leaks (XS-Leaks) are a class of attack in which an attacker's site can derive information about the target site, or about the user's relationship with the target site, by using web platform APIs that enable sites to interact with one another.
- [Cross-site scripting (XSS)](Web-Security-Attacks-XSS--a8a80c2560.md)
  - : In a cross-site scripting (XSS) attack, a website accepts some input crafted by the attacker and mistakenly includes this input in the site's own pages in a way that makes the browser execute it as code. The malicious code can then do anything that the site's own front-end code could do.
- [Insecure Direct Object Reference (IDOR)](Web-Security-Attacks-IDOR--5ea4dc1801.md)
  - : In an Insecure Direct Object Reference (IDOR) attack, the attacker takes advantage of insufficient access control and insecure exposure of object identifiers, such as database keys or file paths.
- [Manipulator in the Middle (MITM)](Web-Security-Attacks-MITM--27dd614a85.md)
  - : In a Manipulator in the Middle (MITM) attack, the attacker inserts themselves between the user's browser and the server, and can see and potentially modify any of the traffic exchanged over HTTP.
- [Phishing](Web-Security-Attacks-Phishing--79333c193b.md)
  - : Phishing is a [social engineering](https://developer.mozilla.org/en-US/docs/Glossary/social%20engineering) attack in which the attacker steals a user's [credentials](https://developer.mozilla.org/en-US/docs/Glossary/credential) by tricking them into believing they are signing into the target site, when in reality they are interacting with a fake site controlled by the attacker.
- [Prototype pollution](Web-Security-Attacks-Prototype_pollution--f454daa973.md)
  - : JavaScript prototype pollution is a vulnerability where an attacker can add or modify properties on an object's prototype. This means malicious values can unexpectedly appear on objects in your application, often leading to logic errors or additional attacks like [cross-site scripting (XSS)](Web-Security-Attacks-XSS--a8a80c2560.md).
- [Server Side Request Forgery (SSRF)](Web-Security-Attacks-SSRF--11c35f0910.md)
  - : Server‑Side Request Forgery (SSRF) is a vulnerability that allows an attacker to make HTTP (or other network) requests to arbitrary destinations. SSRF makes these requests originate from within a server itself, which typically has broader access than an external client.
- [Subdomain takeover](Web-Security-Attacks-Subdomain_takeover--7369d1077c.md)
  - : In a subdomain takeover attack, the attacker gains control over a subdomain of a target domain.
- [Supply chain attacks](Web-Security-Attacks-Supply_chain_attacks--a4d837a183.md)
  - : In a supply chain attack, the attacker compromises part of the site's supply chain, such as any third-party dependencies that it uses.
