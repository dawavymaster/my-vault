---
title: MDN — Security
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c134b23e10557b271df49ef1093d8bc483f06bb502da77dda6e4bbeaeee20733
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1363
---

# MDN — Security

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CDN](../glossary/Glossary-CDN--86c95fcbcc.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Website security](../learn_web_development/Learn_web_development-Extensions-Server-side-First_steps-Website_--96d6415b16.md) · [Trusted Types API](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Fetch metadata](../web-http/Web-HTTP-Guides-Fetch_metadata--9e4201ba1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Web security is the practice of protecting websites and their users from damage caused by malicious third parties, who are generally called _attackers_.

The kind of damage done can be reputational, financial, or even physical. It can target data that should be kept private to users, or actions that should be only made available to particular users. The motivations of attackers might be financial, political, or personal.

In this part of MDN we've written guides to help web developers understand how to protect their websites, and their users, against these attacks.

The documentation is organized into four main sections:

- [Attacks](Web-Security-Attacks--19698f10d2.md)
- [Defenses](Web-Security-Defenses--481c066f10.md)
- [Threat modeling](Web-Security-Threat_modeling--3ff304a90f.md)
- [Authentication](Web-Security-Authentication--500be65aa8.md)

In this page we'll introduce each of these sections and list the guides they contain. First though, we'll list the core security practices that web developers should follow.

## Core security practices

Web security can be overwhelming: there are a lot of potential threats, defenses are often complex and multilayered, and the set of threats you need to consider are highly dependent on what exactly your website is doing. In this section we'll summarize what we think are the most important things you can do, that will offer protection against most of the threats you will encounter.

- **Use [HTTPS](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)** to serve all your site's pages and subresources.

- **Set a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)** for your site.
  - If possible, set a [strict CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md), but if not, at least set a policy that [disallows inline JavaScript](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md).
  - Set the [`frame-ancestors`](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) CSP directive, to control whether pages can be embedded in nested browsing contexts.

  - Set the [`require-trusted-types-for`](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) CSP directive, to help ensure that content has been sanitized before it is passed to potentially dangerous APIs.

- **Control cross-origin requests**: consider whether and in which circumstances you want to allow other [origins](../glossary/Glossary-Origin--63ebd9f4a6.md) to make requests to your site, and use [fetch metadata](../web-http/Web-HTTP-Guides-Fetch_metadata--9e4201ba1a.md) to control this.

- **Limit access to any cookies your site sets**. In particular:
  - Set the [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) attribute to `Strict` if possible, or `Lax` otherwise.
  - Set the [`Secure`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) and [`HttpOnly`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) attributes, if possible.
  - Minimize the lifetime of cookies that are used to represent logged-in users.

- **Handle input securely**: if your site accepts input from the user or another system, [validate it](Web-Security-Defenses-Input_validation--5b57541dd8.md). Before integrating any input into your site's pages, perform [output encoding](Web-Security-Attacks-XSS--a8a80c2560.md) or [sanitization](Web-Security-Attacks-XSS--a8a80c2560.md).

- **Use [Subresource Integrity](Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md)** for any scripts that you load from external sources (such as [CDNs](../glossary/Glossary-CDN--86c95fcbcc.md)).

- **Use strong authentication methods**: if you authenticate users on your site, don't use [passwords](Web-Security-Authentication-Passwords--0eee1f6e36.md) alone. [Passkeys](Web-Security-Authentication-Passkeys--6819691f01.md) are the most secure authentication method, but if you can't use them, then [time-based one-time passwords (TOTP)](Web-Security-Authentication-OTP--ed27cbe3d7.md) are more secure than traditional passwords.

- **Follow good [operational security practices](Web-Security-Defenses-Operational_security--9369c08674.md)**: control access to your project's source code, handle secrets securely, and control your dependencies.

See also the [Secure Web Application Guidelines](https://w3c-cg.github.io/swag/docs/swag.html).

## Attacks

The [Attacks](Web-Security-Attacks--19698f10d2.md) section includes guides to common attacks on websites. An attack is a specific technique that an attacker can use to harm websites or their users.

Each guide covers a specific attack (or class of related attacks), explaining how it works, the conditions under which a website becomes vulnerable, and how to defend against it.

The attacks described include:

- [Clickjacking](Web-Security-Attacks-Clickjacking--bee057a65d.md)
- [Cross-site request forgery (CSRF)](Web-Security-Attacks-CSRF--1e41b0dd19.md)
- [Cross-site leaks (XS-Leaks)](Web-Security-Attacks-XS-Leaks--a56566c2ba.md)
- [Cross-site scripting (XSS)](Web-Security-Attacks-XSS--a8a80c2560.md)
- [Insecure Direct Object Reference (IDOR)](Web-Security-Attacks-IDOR--5ea4dc1801.md)
- [Manipulator in the Middle (MITM)](Web-Security-Attacks-MITM--27dd614a85.md)
- [Phishing](Web-Security-Attacks-Phishing--79333c193b.md)
- [Prototype pollution](Web-Security-Attacks-Prototype_pollution--f454daa973.md)
- [Server Side Request Forgery (SSRF)](Web-Security-Attacks-SSRF--11c35f0910.md)
- [Subdomain takeover](Web-Security-Attacks-Subdomain_takeover--7369d1077c.md)
- [Supply chain attacks](Web-Security-Attacks-Supply_chain_attacks--a4d837a183.md)

## Defenses

The [Defenses](Web-Security-Defenses--481c066f10.md) section includes guides to features or practices that you can use to protect yourself against various attacks. In general, there's a many-to-many relationship between attack and defenses. That is, a single defense can protect against multiple attacks, and defending against a single attack may require multiple defenses, so as to provide defense in depth.

In this section we document the following defenses:

- [Certificate transparency](Web-Security-Defenses-Certificate_Transparency--65a3e155ce.md)
- [Input validation](Web-Security-Defenses-Input_validation--5b57541dd8.md)
- [Mixed content blocking](Web-Security-Defenses-Mixed_content--f806bcc768.md)
- [Operational security](Web-Security-Defenses-Operational_security--9369c08674.md)
- [Same-origin policy](Web-Security-Defenses-Same-origin_policy--4710be36ce.md)
- [Secure contexts](Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md)
- [Subresource integrity](Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md)
- [Transport Layer Security (TLS)](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)
- [User activation](Web-Security-Defenses-User_activation--971dd5fee9.md)

Note that not all defenses are described in this section: some, such as [CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) or [trusted types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md), are described inside the technology area of which they are a part.

## Threat modeling

Not all websites are vulnerable to all attacks: which attacks a developer needs to worry about depends on the features that the site provides and how they are implemented.

[Threat modeling](Web-Security-Threat_modeling--3ff304a90f.md) is a process that web developers can follow to develop a structured representation of the potential threats that their site faces, and the corresponding defenses that they should employ.

That is, threat modeling helps you understand which attacks you need to defend against, and how to defend against them.

## Authentication

Authentication is the process of verifying that an entity — such as a user of a website — is who they claim to be. You'll most likely need to think about authentication if you want users to sign into your website.

If users can log into your website, there are typically things logged-in users can do, or data they can access, that you don't want to make generally available. This makes user account access one of the most valuable targets for attackers.

In this set of guides we'll look at the main techniques available for authenticating users on the web, and good practices for them. We describe four methods:

- [Passwords](Web-Security-Authentication-Passwords--0eee1f6e36.md)
- [One-time passwords (OTP)](Web-Security-Authentication-OTP--ed27cbe3d7.md)
- [Federated identity](Web-Security-Authentication-Federated_identity--55e2217e06.md)
- [Passkeys](Web-Security-Authentication-Passkeys--6819691f01.md)

In this section we also outline good practices for [session management](Web-Security-Authentication-Session_management--ed6b034233.md), which is how a website remembers the signed-in status of a user.

## HTTP Observatory

The [HTTP Observatory](https://developer.mozilla.org/en-US/observatory) tool enables you to scan your website to check whether it's following certain good security practices. Our [Practical security implementation guides](Web-Security-Practical_implementation_guides--67789f8967.md) provide explanations of how to implement these practices, and the threats they defend against.

## See also

- [Privacy on the web](../web-privacy/Web-Privacy--0ba38ab3ea.md)
- [Learn: Website security](../learn_web_development/Learn_web_development-Extensions-Server-side-First_steps-Website_--96d6415b16.md)
- [OWASP Cheat Sheet series](https://cheatsheetseries.owasp.org/index.html)
