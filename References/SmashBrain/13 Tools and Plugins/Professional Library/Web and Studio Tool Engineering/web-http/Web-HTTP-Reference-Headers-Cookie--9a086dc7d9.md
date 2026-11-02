---
title: MDN — Cookie header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cookie
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff8bfff90617f4fd0b5f58c7f9dbd0bf3dd8fc74f9ebc90f72f8b1b8e0281cab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — Cookie header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cookie Store API](../web-api/Web-API-Cookie_Store_API--9f8cdf11b8.md) · [Document: cookie property](../web-api/Web-API-Document-cookie--d7837dab31.md) · [Using HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) · [Set-Cookie header](Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [Cookies Having Independent Partitioned State (CHIPS)](../web-privacy/Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cookie) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cookie/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/cookie/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Cookie`

## Reference text

The HTTP **`Cookie`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) contains stored [HTTP cookies](Web-HTTP-Guides-Cookies--2b8b00f01b.md) associated with the server (i.e., previously sent by the server with the [Set-Cookie](Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) header or set in JavaScript using [Document.cookie](../web-api/Web-API-Document-cookie--d7837dab31.md)).

The `Cookie` header is optional and may be omitted if, for example, the browser's privacy settings block cookies.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Cookie: <cookie-list>
Cookie: name=value
Cookie: name=value; name2=value2; name3=value3
```

## Directives

- `<cookie-list>`
  - : A list of name-value pairs in the form of `<cookie-name>=<cookie-value>`.
    Pairs in the list are separated by a semicolon and a space.

## Examples

### Sending cookies

```http
Cookie: PHPSESSID=298zf09hf012fh2; csrftoken=u32t4o3tb3gg43; _gat=1
```

### Cookies with the same name

Multiple cookies can have the same name if they were set with different `Path` or `Domain` attributes.
This includes the case where one cookie was set with a `Domain` attribute and the other without, even if they apply to the same host. If more than one matches a request, the browser can include all of them in the `Cookie` header.

Partitioned cookies are keyed on the top-level site as well, so cookies can have the same name if set by the same host in two different embedding contexts. See [CHIPS](../web-privacy/Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md).

For example, suppose separate responses from the same host set these cookies:

```http
Set-Cookie: theme=light; Path=/
Set-Cookie: theme=dark; Path=/docs
```

A request to `/docs` can contain both of them:

```http
Cookie: theme=dark; theme=light
```

The `Cookie` header does not include the cookies' attributes, and the cookie entries are unordered, so the server cannot determine their paths or domains from the header alone.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cookie)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cookie)

## See also

- [413 Content Too Large](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/413)
- [Set-Cookie](Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md)
- [Document.cookie](../web-api/Web-API-Document-cookie--d7837dab31.md)
- [Cookie Store API](../web-api/Web-API-Cookie_Store_API--9f8cdf11b8.md)
