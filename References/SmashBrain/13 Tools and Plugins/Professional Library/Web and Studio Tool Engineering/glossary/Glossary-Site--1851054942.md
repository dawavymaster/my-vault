---
title: MDN — Site
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Site
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ac1c8f5bb61c81293332a343c93c945a96ff71b0e01656aaa5c4292dda3af35
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 357
---

# MDN — Site

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](Glossary-Origin--63ebd9f4a6.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Site) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/site/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/site/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Informally, a _site_ is a website, which is a collection of web pages, served from the same domain and maintained by a single organization, defined by its [registrable domain](https://developer.mozilla.org/en-US/docs/Glossary/registrable%20domain).

Browsers sometimes need to distinguish precisely between different sites. For example, the browser must only send [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) cookies to the same site that set them.

For this more precise definition a site is determined by the _registrable domain_ portion of the domain name. The registrable domain consists of an entry in the [Public Suffix List](https://publicsuffix.org/list/) plus the portion of the domain name just before it. This means that, for example, `theguardian.co.uk`, `sussex.ac.uk`, and `bookshop.org` are all registrable domains.

According to this definition, `support.mozilla.org` and `developer.mozilla.org` are part of the same site, because `mozilla.org` is a registrable domain.

In some contexts, the scheme is also considered when differentiating sites. This would make `http://vpl.ca` and `https://vpl.ca` different sites. Including the scheme prevents an insecure (HTTP) site from being treated as the same site as a secure (HTTPS) site. A definition that considers the scheme is sometimes called a _schemeful same-site_. This stricter definition is applied in the rules for handling [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) cookies.

> [!NOTE]
> Browsers sometimes make security decisions (for example, deciding which resources a script can access) based on the [Origin](Glossary-Origin--63ebd9f4a6.md) of a resource. This is a more restrictive concept than the site, encompassing the scheme, the whole domain, and the port. See also [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md).

## Examples

These are the same site because the registrable domain of `mozilla.org` is the same:

- `https://developer.mozilla.org/en-US/docs/`
- `https://support.mozilla.org/en-US/`

These are considered the same site because the port number is ignored when determining the site:

- `https://example.com:8080`
- `https://example.com`

These are not the same site because the registrable domain of the two URLs differs:

- `https://developer.mozilla.org/en-US/docs/`
- `https://example.com`

These are the same site, or different sites if the scheme is considered:

- `http://example.com`
- `https://example.com`

## See also

- [What is a URL](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md)
- Related glossary terms:
  - [Origin](Glossary-Origin--63ebd9f4a6.md)
  - [Registrable domain](https://developer.mozilla.org/en-US/docs/Glossary/Registrable%20domain)
- [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)
