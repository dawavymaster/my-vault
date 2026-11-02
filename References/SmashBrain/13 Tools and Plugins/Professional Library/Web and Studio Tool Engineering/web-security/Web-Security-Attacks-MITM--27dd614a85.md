---
title: MDN — Manipulator in the Middle (MITM)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/MITM
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea3e51360e809f19b12c22870177ae46614f7ab97f3560a85dcb147587d54d98
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 280
---

# MDN — Manipulator in the Middle (MITM)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [Transport Layer Security (TLS)](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/MITM) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/mitm/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/mitm/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

In a Manipulator in the Middle (MITM) attack, the attacker inserts themselves between two entities that are trying to communicating with each other.

On the web, an MITM attack generally takes place between the user's browser and the server, and enables the attacker to see and potentially modify any of the traffic exchanged over HTTP.

A common way for an attacker to execute an MITM attack is to set up a wireless access point in a public place, such as a cafe or an airport, and wait for a victim to connect to it. If a victim does connect, then the attacker will be able to read and modify any data exchanged between the user's browser and any sites they connect to.

## Defenses against MITM

The primary defense against MITM is to serve your site over [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS) (HTTP over [TLS](../glossary/Glossary-TLS--e0a20952b0.md)). HTTPS prevents an attacker from reading traffic, or from modifying it in a predictable way.

You should serve all pages over HTTPS, not just pages that you consider especially sensitive.

The [TLS guide](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md) describes the main issues to consider here. In particular:

- Use a [secure TLS configuration](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md).

- Implement [server authentication](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md).

- [Serve all resources over TLS](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md): not only HTML documents but all subresources such as scripts, stylesheets, images, and fonts.

- If you redirect HTTP requests to use HTTPS, implement [strict transport security (HSTS)](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md).

## See also

- [Let's Encrypt](https://letsencrypt.org/)
- [TLS Recommended Configurations](https://wiki.mozilla.org/Security/Server_Side_TLS#Recommended_configurations)
- [Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- [HTTP Strict Transport Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html)
