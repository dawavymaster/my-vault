---
title: MDN — Save-Data header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 841a16ba14eeea27fa99e81b96502f6652e0455763288104f598a636e20574b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 463
upstream_status:
- experimental
---

# MDN — Save-Data header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`prefers-reduced-data` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-data--7c45c2b70e.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Downlink header](Web-HTTP-Reference-Headers-Downlink--ad02d3134f.md) · [RTT header](Web-HTTP-Reference-Headers-RTT--fd24d12853.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/save-data/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/save-data/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Save-Data`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data)

The HTTP **`Save-Data`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is a [network client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) which indicates the client's preference for reduced data usage.
This could be for reasons such as high transfer costs, slow connection speeds, etc.

`Save-Data` is a [low entropy hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md), and hence may be sent by the client even if not requested by the server using an [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) response header.
Further, it should be used to reduce data sent to the client irrespective of the values of other client hints that indicate network capability, like [Downlink](Web-HTTP-Reference-Headers-Downlink--ad02d3134f.md) and [RTT](Web-HTTP-Reference-Headers-RTT--fd24d12853.md).

A value of `On` indicates explicit user opt-in into a reduced data usage mode on the client.
When communicated to origins, this allows them to deliver alternative content to reduce the data downloaded such as smaller image and video resources, different markup and styling, disabled polling and automatic updates, and so on.

> [!NOTE]
> Disabling HTTP/2 Server Push ([RFC 7540](https://www.rfc-editor.org/rfc/rfc7540.html)) may reduce data downloads.
> Note that this feature is no longer supported by default in most major browser engines.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        [Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header),
        <a href="Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md">Client hint</a>
      </td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted response header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header)
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Save-Data: <sd-token>
```

## Directives

- `<sd-token>`
  - : A value indicating whether the client wants to opt in to reduced data usage mode.
    `on` indicates yes, while `off` (the default) indicates no.

## Examples

### Using `Save-Data: on`

The following message requests a resource with `Save-Data` header indicating the client is opting in to reduced data mode:

```http
GET /image.jpg HTTP/1.1
Host: example.com
Save-Data: on
```

The server responds with a `200` response, and the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header indicates that `Save-Data` may have been used to create the response, and caches should be aware of this header to differentiate responses:

```http
HTTP/1.1 200 OK
Content-Length: 102832
Vary: Accept-Encoding, Save-Data
Cache-Control: public, max-age=31536000
Content-Type: image/jpeg

[…]
```

### Omitting `Save-Data`

In this case, the client requests the same resource without the `Save-Data` header:

```http
GET /image.jpg HTTP/1.1
Host: example.com
```

The server's response provides the full version of the content.
The [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header ensures that responses should be separately cached based on the value of the `Save-Data` header.
This can ensure that the user is not served a lower-quality image from the cache when the `Save-Data` header is no longer present (e.g., after having switched from cellular to Wi-Fi).

```http
HTTP/1.1 200 OK
Content-Length: 481770
Vary: Accept-Encoding, Save-Data
Cache-Control: public, max-age=31536000
Content-Type: image/jpeg

[…]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data)

## See also

- CSS `@media` feature [@media/prefers-reduced-data](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-data--7c45c2b70e.md) *[experimental]*
- [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header which indicates that the content served varies depending on the value of `Save-Data` (see [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md))
- [NetworkInformation.saveData](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/saveData)
- [Help Your Users `Save-Data`](https://css-tricks.com/help-users-save-data/) on css-tricks.com
- [Delivering Fast and Light Applications with Save-Data - web.dev](https://web.dev/articles/optimizing-content-efficiency-save-data) on web.dev
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
