---
title: MDN — Sec-CH-Prefers-Color-Scheme header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad254604ea25e2492f6b0f972aaa1441d5b7ab562f8c7bd93063e0eb17b45241
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 579
upstream_status:
- experimental
---

# MDN — Sec-CH-Prefers-Color-Scheme header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md) · [Window: matchMedia() method](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) · [`prefers-color-scheme` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-prefers-color-scheme/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-prefers-color-scheme/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-CH-Prefers-Color-Scheme`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme)*[secure context required]*

The HTTP **`Sec-CH-Prefers-Color-Scheme`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is a [media feature client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) which provides the user's preference for light or dark color themes.
A user indicates their preference through an operating system setting (for example, light or dark mode) or a user agent setting.

If a server signals to a client via the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header that it accepts `Sec-CH-Prefers-Color-Scheme`, the client can then respond with this header to indicate the user's preference for a specific color scheme. The server can send the client appropriately adapted content including images or CSS to display a light or dark mode for subsequent rendered content.

This header is modeled on the [prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media query.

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
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
  </tbody>
</table>

## Usage notes

The **`Sec-CH-Prefers-Color-Scheme`** header allows sites to obtain user color scheme preference at request time; they could then choose to provide the relevant CSS for the user's preference inline, for performance reasons. If the server inlines the CSS, it might want to include a [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) response header specifying `Sec-CH-Prefers-Color-Scheme`, to indicate that the response is tailored for a particular color scheme.

If performance is not a critical consideration in this context, you could instead handle the user's color scheme preference using the [@media/prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) media query, and/or the [Window.matchMedia()](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) API.

`Sec-CH-Prefers-Color-Scheme` is a high entropy hint so the site needs to opt into receiving it by sending an appropriate [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) response header. A user agent may intentionally omit the `Sec-CH-Prefers-Color-Scheme` header to preserve user privacy since the user's preference could, in theory, be used for fingerprinting.

## Syntax

```http
Sec-CH-Prefers-Color-Scheme: <preference>
```

### Directives

- `<preference>`
  - : A string indicating the user agent's preference for dark or light content: `"light"` or `"dark"`.
    The value may originate from a corresponding setting in the underlying operating system.

## Examples

### Using Sec-CH-Prefers-Color-Scheme

The client makes an initial request to the server:

```http
GET / HTTP/1.1
Host: example.com
```

The server responds, telling the client via [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) that it accepts `Sec-CH-Prefers-Color-Scheme`. In this example [Critical-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Critical-CH) is also used, indicating that `Sec-CH-Prefers-Color-Scheme` is considered a [critical client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md).

```http
HTTP/1.1 200 OK
Content-Type: text/html
Accept-CH: Sec-CH-Prefers-Color-Scheme
Vary: Sec-CH-Prefers-Color-Scheme
Critical-CH: Sec-CH-Prefers-Color-Scheme
```

> [!NOTE]
> We've also specified `Sec-CH-Prefers-Color-Scheme` in the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header to indicate that responses should be separately cached based on the value of this header (even if the URL stays the same).
> Each header listed in the `Critical-CH` header should also be present in the `Accept-CH` and `Vary` headers.

The client automatically retries the request (due to `Critical-CH` being specified above), telling the server via `Sec-CH-Prefers-Color-Scheme` that it has a user preference for dark content:

```http
GET / HTTP/1.1
Host: example.com
Sec-CH-Prefers-Color-Scheme: "dark"
```

The client will include the header in subsequent requests in the current session, unless the `Accept-CH` changes in responses to indicate that it is no longer supported by the server.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme)

## See also

- [Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)
- [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md)
- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
- [HTTP Caching varying responses](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header
- [@media/prefers-color-scheme](../web-css/Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) CSS media query
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
