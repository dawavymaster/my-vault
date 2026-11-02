---
title: MDN — Defenses
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Defenses
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 73485bb6fefa82fd2dafba5a2c10cd70d65a52cb33692c98b11f9350e0f263c9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 476
---

# MDN — Defenses

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CDN](../glossary/Glossary-CDN--86c95fcbcc.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [Attacks](Web-Security-Attacks--19698f10d2.md) · [Manipulator in the Middle (MITM)](Web-Security-Attacks-MITM--27dd614a85.md) · [Certificate Transparency](Web-Security-Defenses-Certificate_Transparency--65a3e155ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

These pages describe web platform features that provide defenses against one or more security attacks.

As a rule, there's a many-to-many relationship between attacks and defenses. In each of our [attacks guides](Web-Security-Attacks--19698f10d2.md) we describe the specific defenses against that attack. In the defenses pages listed below, we provide a broader overview of these defenses and how they work.

- [Certificate transparency](Web-Security-Defenses-Certificate_Transparency--65a3e155ce.md)
  - : Provides a publicly visible log of issued [TLS](../glossary/Glossary-TLS--e0a20952b0.md) certificates, making it easier to detect those which were malicious or incorrectly issued.
- [Input validation](Web-Security-Defenses-Input_validation--5b57541dd8.md)
  - : Checking that input provided by the user is what the site expects.
- [Mixed content blocking](Web-Security-Defenses-Mixed_content--f806bcc768.md)
  - : Prevents a document that was delivered over HTTPS from loading subresources (such as scripts, images, or fonts) over HTTP.
- [Operational security](Web-Security-Defenses-Operational_security--9369c08674.md)
  - : Security practices that are concerned with the processes to follow in developing, building, shipping, and updating a project.
- [Same-origin policy](Web-Security-Defenses-Same-origin_policy--4710be36ce.md)
  - : Restricts the ways in which content loaded from one [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) can access content loaded from a different origin. It controls the extent to which websites can access each other's state.
- [Secure contexts](Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md)
  - : A secure context is a `Window` or `Worker` for which certain standards of authentication and confidentiality are met. This usually means that it was delivered over [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS). Code running in a secure context is able to use powerful web APIs that are not made available in insecure contexts.
- [Subresource integrity](Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md)
  - : Enables a website to verify that scripts and stylesheets loaded from an external source (such as a [CDN](../glossary/Glossary-CDN--86c95fcbcc.md)) have the expected content, and have not been modified.
- [Transport Layer Security (TLS)](Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)
  - : Enables a client to communicate securely with a server across an untrusted network. Most notably, on the web, it's used to secure HTTP connections: the resulting protocol is called [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS). HTTPS is the only real defense against [Manipulator in the Middle (MITM)](Web-Security-Attacks-MITM--27dd614a85.md) attacks.
- [User activation](Web-Security-Defenses-User_activation--971dd5fee9.md)
  - : To protect the user from potentially malicious websites, certain powerful APIs can only be used when the user meaning the user is currently interacting with the web page, or has interacted with the page at least once since it loaded.
- [Local network access](Web-Security-Defenses-Local_network_access--6dce3c842d.md)
  - : The local network access technology places restrictions on the ability of websites to make requests to the user's local network, mitigating the risk of attacks such as cross-site request forgeries. This article explains how local network access works, and what web developers need to do to interact with it.
