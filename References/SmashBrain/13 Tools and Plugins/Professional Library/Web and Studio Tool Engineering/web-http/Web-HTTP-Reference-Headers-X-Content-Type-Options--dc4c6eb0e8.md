---
title: MDN — X-Content-Type-Options header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9437e3341df5481394e46b2bdf0dd9543df3a3dbfc5fdfc741e5314068efe303
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 402
---

# MDN — X-Content-Type-Options header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request: destination property](../web-api/Web-API-Request-destination--0e9848a408.md) · [Media types (MIME types)](Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Content-Type header](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [Cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/x-content-type-options/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/x-content-type-options/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.X-Content-Type-Options`

## Reference text

The HTTP **`X-Content-Type-Options`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) indicates that the [MIME types](Web-HTTP-Guides-MIME_types--58888ec1a1.md) advertised in the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) headers should be respected and not changed.
The header allows you to avoid [MIME type sniffing](Web-HTTP-Guides-MIME_types--58888ec1a1.md) by specifying that the MIME types are deliberately configured.

Site security testers usually expect this header to be set (and that the `Content-Type` header is correctly set for all resources).

The `nosniff` directive has two effects depending on the context:

- **Request blocking**: For requests with a [destination](../web-api/Web-API-Request-destination--0e9848a408.md) of `"script"` or `"style"`, the browser blocks the response if the MIME type doesn't match an expected type (a [JavaScript MIME type](https://html.spec.whatwg.org/multipage/scripting.html#javascript-mime-type) for scripts, or `text/css` for stylesheets). See the [Fetch specification](https://fetch.spec.whatwg.org/#ref-for-determine-nosniff) for details.
- **MIME type sniffing disabled**: For other response types, including navigations to a new HTML document, the browser uses the supplied [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) as-is instead of examining the content to infer the type.
  For example, if a server sends a response with `Content-Type: text/plain` and `X-Content-Type-Options: nosniff`, the browser will not interpret it as HTML, even if the content contains HTML markup.
  This prevents [XSS-attacks](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) where user-uploaded content is executed as an HTML document, even if the browser has specified that it should be treated as plain text (or some other type).
  See the [MIME Sniffing specification](https://mimesniff.spec.whatwg.org/#mime-type-sniffing-algorithm) for details.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden response header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20response%20header%20name)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
X-Content-Type-Options: nosniff
```

## Directives

- `nosniff`
  - : Blocks a request if the request destination is of type `style` and the MIME type is not `text/css`, or of type `script` and the MIME type is not a [JavaScript MIME type](https://html.spec.whatwg.org/multipage/scripting.html#javascript-mime-type).

    It also prevents MIME type sniffing for all other response types, causing the browser to use the declared [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) without examining the response content.
    In particular it prevents a browser from treating a response as `text/html` when it is loaded in a browsing context and the `Content-Type` header is absent or indicates a non-HTML type.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options)

## See also

- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)
- The [original definition](https://learn.microsoft.com/en-us/archive/blogs/ie/ie8-security-part-vi-beta-2-update) of X-Content-Type-Options by Microsoft.
- Use [HTTP Observatory](https://developer.mozilla.org/en-US/observatory) to test the security configuration of websites (including this header).
- [Mitigating MIME Confusion Attacks in Firefox](https://blog.mozilla.org/security/2016/08/26/mitigating-mime-confusion-attacks-in-firefox/)
