---
title: MDN — Sec-CH-Prefers-Reduced-Motion header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Reduced-Motion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77c89f5fe632dc8751e0cf924b463c047c3e13a3f795d7d6afdac81abea93fc1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 450
upstream_status:
- experimental
---

# MDN — Sec-CH-Prefers-Reduced-Motion header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md) · [`prefers-reduced-motion` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Reduced-Motion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-prefers-reduced-motion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-ch-prefers-reduced-motion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-CH-Prefers-Reduced-Motion`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Reduced-Motion)*[secure context required]*

The HTTP **`Sec-CH-Prefers-Reduced-Motion`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) is a [user agent client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) which indicates the user agent's preference for animations to be displayed with reduced motion.

If a server signals to a client via the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header that it accepts `Sec-CH-Prefers-Reduced-Motion`, the client can then respond with this header to indicate the user's preference for reduced motion. The server can send the client appropriately adapted content, for example, JavaScript or CSS, to reduce the motion of any animations presented on subsequent rendered content. This could include reducing the speed or amplitude of movement to reduce discomfort for those with vestibular motion disorders.

This header is modeled on the [prefers-reduced-motion](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) media query.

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

## Syntax

```http
Sec-CH-Prefers-Reduced-Motion: <preference>
```

### Directives

- `<preference>`
  - : The user agent's preference for reduced-motion animations. This is often taken from the underlying operating system's setting. The value of this directive can be either `no-preference` or `reduce`.

## Examples

### Using Sec-CH-Prefers-Reduced-Motion

The client makes an initial request to the server:

```http
GET / HTTP/1.1
Host: example.com
```

The server responds, telling the client via [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) that it accepts `Sec-CH-Prefers-Reduced-Motion`. In this example [Critical-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Critical-CH) is also used, indicating that `Sec-CH-Prefers-Reduced-Motion` is considered a [critical client hint](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md).

```http
HTTP/1.1 200 OK
Content-Type: text/html
Accept-CH: Sec-CH-Prefers-Reduced-Motion
Vary: Sec-CH-Prefers-Reduced-Motion
Critical-CH: Sec-CH-Prefers-Reduced-Motion
```

> [!NOTE]
> We've also specified `Sec-CH-Prefers-Reduced-Motion` in the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header to indicate to the browser that the served content will differ based on this header value, even if the URL stays the same, so the browser shouldn't just use an existing cached response and instead should cache this response separately. Each header listed in the `Critical-CH` header should also be present in the `Accept-CH` and `Vary` headers.

The client automatically retries the request (due to `Critical-CH` being specified above), telling the server via `Sec-CH-Prefers-Reduced-Motion` that it has a user preference for reduced-motion animations:

```http
GET / HTTP/1.1
Host: example.com
Sec-CH-Prefers-Reduced-Motion: "reduce"
```

The client will include the header in subsequent requests in the current session unless the `Accept-CH` changes in responses to indicate that it is no longer supported by the server.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Reduced-Motion)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Reduced-Motion)

## See also

- [Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)
- [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md)
- [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)
- [@media/prefers-reduced-motion](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) CSS media query
- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
