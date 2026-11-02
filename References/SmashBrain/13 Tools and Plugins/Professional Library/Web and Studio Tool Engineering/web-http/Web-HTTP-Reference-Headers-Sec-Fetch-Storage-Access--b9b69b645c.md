---
title: MDN — Sec-Fetch-Storage-Access header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Storage-Access
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 01463b5c0c84aa1916b611ee7eb30f4342280f5dfc145802eed1b6dcea3b7652
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 399
---

# MDN — Sec-Fetch-Storage-Access header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request: credentials property](../web-api/Web-API-Request-credentials--6a56f4f003.md) · [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) · [Using the Storage Access API](../web-api/Web-API-Storage_Access_API-Using--207b45cee0.md) · [Activate-Storage-Access header](Web-HTTP-Reference-Headers-Activate-Storage-Access--e4217b5c44.md) · [Origin header](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) · [State Partitioning](../web-privacy/Web-Privacy-Guides-State_Partitioning--0a27eccc67.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Storage-Access) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-fetch-storage-access/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-fetch-storage-access/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Fetch-Storage-Access`

## Reference text

The HTTP **`Sec-Fetch-Storage-Access`** [fetch metadata request header](https://developer.mozilla.org/en-US/docs/Glossary/fetch%20metadata%20request%20header) provides the "storage access status" for the current fetch context.

The status can indicate that permission to access [unpartitioned](../web-privacy/Web-Privacy-Guides-State_Partitioning--0a27eccc67.md) third-party cookies:

- Is not granted.
- Has been granted but not activated for the current request context.
- Has been granted for the current request content, and the cookies have been sent with the request.

Supporting browsers must include this header on cross-site requests when the request credential mode is [`include`](../web-api/Web-API-Request-credentials--6a56f4f003.md).
The header should not be sent with same-site requests (since those requests cannot involve cross-site cookies), or if the request's [credentials mode](../web-api/Web-API-Request-credentials--6a56f4f003.md) is "omit".
The requested resource must also have a [potentially trustworthy origin](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).

If a storage access permission has been granted but not activated, a server can respond with [Activate-Storage-Access](Web-HTTP-Reference-Headers-Activate-Storage-Access--e4217b5c44.md) to request activation of the permission for the context.
For more information see [Storage access headers](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) in the [Storage Access API](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) overview.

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
Sec-Fetch-Storage-Access: none
Sec-Fetch-Storage-Access: inactive
Sec-Fetch-Storage-Access: active
```

## Directives

A value indicating the storage access status for the current fetch context.
The following values are allowed (servers should ignore other values):

- `none`
  - : The context does not have the `storage-access` permission or access to unpartitioned cookies.
- `inactive`
  - : The context has the `storage-access` permission, but has not opted into using it (and does not have unpartitioned cookie access through other means).
    If this value is set, then the [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) request header should also be set.
- `active`
  - : The context has unpartitioned cookie access.
    If this value is set, then the [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) request header should also be set.

## Examples

See [Examples](Web-HTTP-Reference-Headers-Activate-Storage-Access--e4217b5c44.md) in [Activate-Storage-Access](Web-HTTP-Reference-Headers-Activate-Storage-Access--e4217b5c44.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Storage-Access)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Storage-Access)

## See also

- [Activate-Storage-Access](Web-HTTP-Reference-Headers-Activate-Storage-Access--e4217b5c44.md)
- [Storage access headers](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) in _Storage Access API_
- [Storage access header sequences](../web-api/Web-API-Storage_Access_API--f0efcb2aca.md) in _Storage Access API_
- [Using the Storage Access API](../web-api/Web-API-Storage_Access_API-Using--207b45cee0.md)
- [Fetch Metadata Request Headers playground](https://secmetadata.appspot.com/) (secmetadata.appspot.com)
