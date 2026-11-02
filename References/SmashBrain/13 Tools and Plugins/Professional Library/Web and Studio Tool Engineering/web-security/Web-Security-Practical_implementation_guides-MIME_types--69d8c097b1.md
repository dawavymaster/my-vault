---
title: MDN — MIME type verification
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/MIME_types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b1ed6162c55d7ff893105c45cd26fdf66fc7de859bc236d0d2f1ffd57407f7d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — MIME type verification

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Properly configuring server MIME types](../learn_web_development/Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Content-Type header](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [X-Content-Type-Options header](../web-http/Web-HTTP-Reference-Headers-X-Content-Type-Options--dc4c6eb0e8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/MIME_types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/mime_types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/mime_types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [`X-Content-Type-Options`](../web-http/Web-HTTP-Reference-Headers-X-Content-Type-Options--dc4c6eb0e8.md) header informs browsers not to load scripts and stylesheets unless the server indicates the correct [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type).

## Problem

Without proper MIME type verification, browsers might incorrectly detect non-script and non-stylesheet files as scripts or stylesheets. This error allows potentially malicious files to be loaded via [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) and [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) elements as part of Cross-site scripting ([XSS](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting)) attacks.

## Solution

All sites must set the `X-Content-Type-Options` header with a value of `nosniff`, and set appropriate MIME types for the files they serve (i.e., via the [`Content-Type`](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header).

`nosniff` blocks a request if the request destination:

- is of type `style` and the MIME type is not `text/css`.
- is of type `script` and the MIME type is not a valid [JavaScript MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).

## Examples

Prevent browsers from incorrectly detecting non-stylesheets as stylesheets and non-scripts as scripts:

```http
X-Content-Type-Options: nosniff
```

## See also

- [MIME types (IANA media types): MIME sniffing](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md)
- [Properly configuring server MIME types](../learn_web_development/Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md)
