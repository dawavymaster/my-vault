---
title: 'MDN — urn: URLs'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/urn
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 007e6c55ae58216c2d511edc6c878326e0fa25b97f99f563eecb3a650ace10e1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — urn: URLs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [URIs](Web-URI--bf798014c0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/urn) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/urn/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/urn/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-scheme`
- spec-urls: `https://datatracker.ietf.org/doc/html/rfc8141`

## Reference text

A Uniform Resource Name (URN) is a URI that identifies a resource by name in a particular namespace.
URNs provide globally-unique names for resources as opposed to providing information about their location (URL).

## Syntax

```url
urn:<NID>:<NSS>
```

- `<NID>`
  - : A NID (Namespace Identifier) is a case-insensitive identifier for the namespace (e.g., `ISBN` and `isbn` are equivalent).
    NIDs are maintained by [registries such as IANA](https://www.iana.org/assignments/urn-namespaces), and their resolution depends on the specific namespace.
    For instance, the `ISBN` NID resolution is handled by [International ISBN Agency](https://www.isbn-international.org/) systems.
- `<NSS>`
  - : The NSS (Namespace Specific String) is a string unique within a URN namespace.
    The combination of the NID (unique across the entire "urn" scheme) and the NSS ensures that the resulting URN is globally unique.

## Examples

### ISBN URN

This ISBN corresponds to the book [Nineteen Eighty-Four by George Orwell](https://isbnsearch.org/isbn/9780141036144):

```url
urn:isbn:9780141036144
```

### IETF URN

This URN corresponds to the IETF specification [RFC 7230](https://www.rfc-editor.org/rfc/rfc7230.html):

```url
urn:ietf:rfc:7230
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/urn)

## See also

- [URIs](Web-URI--bf798014c0.md)
- [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md)
- [IANA list of URI schemes](https://www.iana.org/assignments/uri-schemes)
