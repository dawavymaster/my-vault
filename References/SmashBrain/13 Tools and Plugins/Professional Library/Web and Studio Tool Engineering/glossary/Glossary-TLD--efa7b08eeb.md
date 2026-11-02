---
title: MDN — TLD
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/TLD
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0a841841ec68816fc138793984097b565be4a640e02e48d5c1000a16486cd79
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 248
---

# MDN — TLD

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARPA](Glossary-ARPA--744bcc100c.md) · [Domain](Glossary-Domain--4aea22d6a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/TLD) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/tld/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/tld/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A TLD (_top-level domain_) is the most generic [domain](Glossary-Domain--4aea22d6a5.md) in the Internet's hierarchical [DNS](https://developer.mozilla.org/en-US/docs/Glossary/DNS) (domain name system). A TLD is the final component of a [domain name](https://developer.mozilla.org/en-US/docs/Glossary/domain%20name), for example, "org" in `developer.mozilla.org`.

[ICANN](https://developer.mozilla.org/en-US/docs/Glossary/ICANN) (Internet Corporation for Assigned Names and Numbers) designates organizations to manage each TLD. Depending on how strict an administrating organization might be, TLD often serves as a clue to the purpose, ownership, or nationality of a website.

Consider an example Internet address: `https://developer.mozilla.org`
Here org is the TLD; mozilla.org is the second-level domain name; and developer is a subdomain name. All together, these constitute a fully-qualified domain name; the addition of https\:// makes this a complete URL.

[IANA](https://developer.mozilla.org/en-US/docs/Glossary/IANA) today distinguishes the following groups of top-level domains:

- country-code top-level domains (ccTLD)
  - : Two-character domains established for countries or territories. Example: _.us_ for United States.
- internationalized country code top-level domains (IDN ccTLD)
  - : ccTLDs in non-Latin character sets (e.g., Arabic or Chinese).
- generic top-level domains (gTLD)
  - : Top-level domains with three or more characters.
- unsponsored top-level domains
  - : Domains that operate directly under policies established by ICANN processes for the global Internet community, for example "com" and "edu".
- sponsored top-level domains (sTLD)
  - : These domains are proposed and sponsored by private organizations that decide whether an applicant is eligible to use the TLD, based on community theme concepts.
- infrastructure top-level domain
  - : This group consists of one domain, the [Address and Routing Parameter Area](Glossary-ARPA--744bcc100c.md) (ARPA).

## See also

- [TLD](https://en.wikipedia.org/wiki/TLD) on Wikipedia
- [List of top-level domains](https://www.iana.org/domains/root/db)
