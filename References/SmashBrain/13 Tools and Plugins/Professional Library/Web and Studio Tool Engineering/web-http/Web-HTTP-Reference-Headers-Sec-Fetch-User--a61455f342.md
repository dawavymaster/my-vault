---
title: MDN — Sec-Fetch-User header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-User
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9838fe00496bd8139ca28fa5dc81516bb053ebee1543300298ebab9a84b99849
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — Sec-Fetch-User header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch metadata](Web-HTTP-Guides-Fetch_metadata--9e4201ba1a.md) · [Sec-Fetch-Dest header](Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md) · [Sec-Fetch-Mode header](Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md) · [Sec-Fetch-Site header](Web-HTTP-Reference-Headers-Sec-Fetch-Site--d9cd0935b5.md) · [Secure contexts](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-User) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-fetch-user/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-fetch-user/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Fetch-User`

## Reference text

The HTTP **`Sec-Fetch-User`** [fetch metadata request header](Web-HTTP-Guides-Fetch_metadata--9e4201ba1a.md) is sent for requests initiated by user activation, and its value is always `?1`.

A server can use this header to identify whether a navigation request from a document, iframe, etc., was originated by the user.

The header is only included in requests to [potentially trustworthy URLs](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-Fetch-User: ?1
```

## Directives

The value will always be `?1`. When a request is triggered by something other than a user activation, the spec requires browsers to omit the header completely.

## Examples

### Using Sec-Fetch-User

If a user clicks on a page link to another page on the same origin, the resulting request would have the following headers:

```http
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: same-origin
Sec-Fetch-User: ?1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-User)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-User)

## See also

- [Sec-Fetch-Dest](Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md), [Sec-Fetch-Mode](Web-HTTP-Reference-Headers-Sec-Fetch-Mode--c92bdce6c1.md), [Sec-Fetch-Site](Web-HTTP-Reference-Headers-Sec-Fetch-Site--d9cd0935b5.md) fetch metadata request headers
- [Protect your resources from web attacks with Fetch Metadata](https://web.dev/articles/fetch-metadata) (web.dev)
- [Fetch Metadata Request Headers playground](https://secmetadata.appspot.com/) (secmetadata.appspot.com)
