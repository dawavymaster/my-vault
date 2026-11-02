---
title: MDN — URI schemes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6665e66d7f066b51397d56d8d6e94a8f54c5e7e4fc759de5dfa6720b900612f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 392
---

# MDN — URI schemes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [URIs](Web-URI--bf798014c0.md) · [blob: URLs](Web-URI-Reference-Schemes-blob--d410b600bf.md) · [data: URLs](Web-URI-Reference-Schemes-data--70936cbe8a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-component`
- spec-urls: `https://www.rfc-editor.org/info/rfc3986/#section-3.1`

## Reference text

The **scheme** of a URI is the first part of the URI, before the `:` character.
It indicates which protocol the browser must use to fetch the resource.
The scheme may affect how the rest of the URI is structured and interpreted.

## Syntax

```url
protocol:
```

- `protocol`
  - : A sequence of characters that identifies the protocol to use.
    It should consist of only alphanumeric characters and the `+`, `-`, and `.` characters.
    Common schemes are:
    - [`blob`](Web-URI-Reference-Schemes-blob--d410b600bf.md)
      - : Binary Large Object; a pointer to a large in-memory object
    - [`data`](Web-URI-Reference-Schemes-data--70936cbe8a.md)
      - : Data directly embedded in the URL
    - `file`
      - : Host-specific file names
    - `ftp`
      - : [File Transfer Protocol](https://developer.mozilla.org/en-US/docs/Glossary/FTP)
    - `http` / `https`
      - : [Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) (and secure connections)
    - [`javascript`](Web-URI-Reference-Schemes-javascript--32a967a624.md)
      - : URL-embedded JavaScript code
    - `mailto`
      - : Electronic mail address
    - [`resource`](Web-URI-Reference-Schemes-resource--0c433ed2d2.md) [Upstream template: Non-standard_inline]
      - : For Firefox and Firefox browser extensions to load internal resources
    - `ssh`
      - : Secure shell
    - `tel`
      - : Telephone
    - [`urn`](Web-URI-Reference-Schemes-urn--4b5cc8f277.md)
      - : Uniform Resource Names
    - `view-source`
      - : Source code of the resource
    - `ws` / `wss`
      - : [WebSocket connections](../web-api/Web-API-WebSockets_API--04504fba31.md) (and secure connections)

## Description

Consider the following URL:

```url
http://www.example.com:80/path/to/myfile.html?key1=value1&key2=value2#SomewhereInTheDocument
```

`http` is the _scheme_ of the URL, indicating which protocol the browser must use. Usually it is the HTTP protocol or its secured version, HTTPS. The Web requires `http` or `https`, but browsers can open URIs with other schemes, like those that start with `mailto:` (to open a mail client) or `ftp:` (file transfers).

When using URLs in [HTML](../glossary/Glossary-HTML--e5274ed210.md) content, you generally only use a few of these URL schemes. When referring to subresources — that is, files that are being loaded as part of a larger document — you should only use the HTTP and HTTPS schemes. Increasingly, browsers are removing support for using FTP to load subresources, for security reasons.

FTP is still acceptable at the top level (such as typed directly into the browser's URL bar, or the target of a link), although some browsers may delegate loading FTP content to another application.

## Examples

### Different URI schemes

The following example shows different URI formats based on URI scheme.

```url
tel:+1-816-555-1212
git@github.com:mdn/browser-compat-data.git
ftp://example.org/resource.txt
urn:isbn:9780141036144
mailto:help@supercyberhelpdesk.info
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes)

## See also

- [URIs](Web-URI--bf798014c0.md)
- [Data URLs](Web-URI-Reference-Schemes-data--70936cbe8a.md)
- [Resource URLs](Web-URI-Reference-Schemes-resource--0c433ed2d2.md)
- [IANA list of URI schemes](https://www.iana.org/assignments/uri-schemes)
