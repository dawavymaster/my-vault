---
title: MDN — Supply chain attacks
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Supply_chain_attacks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9262b2e0385f9cefe8f32af91f6a51e91963c53d73ddb4d912eba8fbcbd4df46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 728
---

# MDN — Supply chain attacks

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CDN](../glossary/Glossary-CDN--86c95fcbcc.md) · [Hash function](../glossary/Glossary-Hash_function--3dda5cc1df.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Operational security](Web-Security-Defenses-Operational_security--9369c08674.md) · [Subresource Integrity](Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Supply_chain_attacks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/supply_chain_attacks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/supply_chain_attacks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

A _software supply chain_ consists of all the software and tools used to create and maintain a software product. This includes not only the software developed for the product itself but all the software and tools used in its production.

In a supply chain attack, the attacker targets part of the product's supply chain in order to compromise the product itself.

The most obvious example here is a third-party library. If you use, for example, an [npm](https://www.npmjs.com/) package developed by a third party, it has the ability to compromise your site. It may do so deliberately, if it is malicious, or accidentally, if it contains inadvertent vulnerabilities of its own. Essentially, you have to trust your third-party dependencies as much as you trust your own code.

Less obviously, the same principle applies to all the tools you use in creating your software, including code editors, editor plugins, version control systems, build tools, and so on. Any of these tools could insert malicious or vulnerable code into your final software product, in the course of the transformations they apply.

In this document we'll outline practices to follow to secure your software supply chain. It's organized into two main sections:

- [Securing your development environment](#securing_your_development_environment): practices to help ensure your own code isn't compromised.
- [Managing third-party dependencies](#managing_third-party_dependencies): practices to help ensure that your dependencies are not compromised.

## Securing your development environment

One route for a supply chain attack is for an attacker to introduce vulnerabilities or malicious code directly into your own product. Typically, an attacker does this by compromising the account of a project maintainer, or by exploiting weaknesses in the developer tools used by maintainers.

Our guide to [operational security](Web-Security-Defenses-Operational_security--9369c08674.md) describes practices to counter these threats, including:

- [Requiring strong authentication for project maintainers](Web-Security-Defenses-Operational_security--9369c08674.md)
- [Implementing role-based access control for project maintainers](Web-Security-Defenses-Operational_security--9369c08674.md)
- [Evaluating the tools you use](Web-Security-Defenses-Operational_security--9369c08674.md)
- [Securing your configuration](Web-Security-Defenses-Operational_security--9369c08674.md)

## Managing third-party dependencies

Third-party dependencies include not only libraries and frameworks that your code uses, but all third-party tools involved in the development process, including editors, IDEs, source control systems, package managers, and build tools.

Attackers can compromise your project by exploiting weaknesses in these dependencies. Our guide to [operational security](Web-Security-Defenses-Operational_security--9369c08674.md) describes practices to counter these threats, including:

- [Evaluating new dependencies](Web-Security-Defenses-Operational_security--9369c08674.md)
- [Updating existing dependencies](Web-Security-Defenses-Operational_security--9369c08674.md)
- [Maintaining a _Software Bill of Materials_ (SBOM)](Web-Security-Defenses-Operational_security--9369c08674.md)

Additionally, projects should [use Subresource Integrity](#using_subresource_integrity) for scripts and stylesheets that are hosted by a third-party site.

### Using Subresource Integrity

Many websites include externally hosted scripts: most notably, but not exclusively, scripts that are served from a [Content Delivery Network (CDN)](../glossary/Glossary-CDN--86c95fcbcc.md):

```html
<script src="https://cdn.example.org/library.js"></script>
```

This represents a risk to your supply chain: if an attacker can get control of the `cdn.example.org` domain, they can replace the script with a malicious script, and thus compromise your site.

External scripts, like other software dependencies, should be part of your SBOM, but an additional defense is to set the script's [`integrity`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute:

```html
<script
  src="https://cdn.example.org/library.js"
  integrity="sha256-d5f450f7ce715d827de27ca569e183f819d33c1e7601875fd61eccbc98f56c5b"></script>
```

The value of this attribute contains a [cryptographic hash](../glossary/Glossary-Hash_function--3dda5cc1df.md) of the script's contents. If the script has been modified by an attacker, then the browser will refuse to load it, and you will be protected.

This does add an extra maintenance burden: every time the source changes (for example, every time a new version is released) you must update the attribute's value in your code.

The [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element also supports the `integrity` attribute, so you can (and should) use it for CSS stylesheets as well as scripts.

See [Subresource Integrity](Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md) for more details.

## Defense summary checklist

- Follow operational security practices to:
  - [Secure your own development environment](Web-Security-Defenses-Operational_security--9369c08674.md).
  - [Limit the risk of any third-party dependencies](Web-Security-Defenses-Operational_security--9369c08674.md).
- Use [Subresource Integrity](#using_subresource_integrity) for externally referenced scripts and stylesheets.

## See also

- [Software Supply Chain Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) at [owasp.org](https://owasp.org/)
