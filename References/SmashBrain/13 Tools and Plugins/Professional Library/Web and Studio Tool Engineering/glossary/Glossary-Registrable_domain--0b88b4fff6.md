---
title: MDN — Registrable domain
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Registrable_domain
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84a3967606b841cb9f6400980cc1ddbd916c7d329008cab98202ee4be21c328d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — Registrable domain

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Site](Glossary-Site--1851054942.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Registrable_domain) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/registrable_domain/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/registrable_domain/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **registrable domain** is a domain that can be (or has already been) registered by an individual or an organization through a domain name registrar. It's the highest level domain for a single [site](Glossary-Site--1851054942.md) on the web.

Registrable domains are created directly underneath an _effective top-level domain_ (eTLD), such as `.org`, `.com`, or `.ac.uk`. For this reason a registrable domain is sometimes called an "eTLD+1".

For example, all of the following are registrable domains:

```plain
crookedtimber.org
theguardian.com
sussex.ac.uk
```

All domains under a registrable domain belong to the same organization. For example:

```plain
 film.theguardian.com
music.theguardian.com
```

```plain
      news.sussex.ac.uk
      blog.sussex.ac.uk
admissions.sussex.ac.uk
```

Note that not all eTLDs are top-level domains, because many registrars allow organizations to register domains at levels below the top level. In the example above, `.ac.uk` is a subdomain of the top-level `.uk` domain, so `sussex.ac.uk` and `aber.ac.uk` can be registered to different organizations.

Because this is a matter of the registrar's policies, it's impossible to tell algorithmically whether a given domain name suffix (like `.ac.uk`) is publicly registrable or not. The [Public Suffix List](https://publicsuffix.org/) is a list of all suffixes under which organizations can directly register names: that is, it is a list of eTLDs.

## See also

- Related glossary terms:
  - [Site](Glossary-Site--1851054942.md)
- [Registrable domain definition in the URL specification](https://url.spec.whatwg.org/#host-registrable-domain)
- [Public Suffix List](https://publicsuffix.org/)
