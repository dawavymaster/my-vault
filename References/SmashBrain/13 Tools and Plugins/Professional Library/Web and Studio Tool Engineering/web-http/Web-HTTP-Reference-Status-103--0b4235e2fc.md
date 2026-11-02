---
title: MDN — 103 Early Hints
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: baa440a7345d72e15322e076a10ecc6af83913fbd03f61aab1ed8ed28145dc6c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 633
---

# MDN — 103 Early Hints

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`rel="preconnect"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) · [`rel="preload"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/103/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/103/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- browser-compat: `http.status.103`

## Reference text

The HTTP **`103 Early Hints`** [informational response](Web-HTTP-Reference-Status--c471266999.md) may be sent by a server while it is still preparing a response, with hints about the sites and resources that the server expects the final response will link to.
This allows a browser to [preconnect](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) to sites or start [preloading](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) resources even before the server has prepared and sent a final response.
Preloaded resources indicated by early hints are fetched by the client as soon as the hints are received.

The early hint response is primarily intended for use with the [Link](Web-HTTP-Reference-Headers-Link--1933920007.md) header, which indicates the resources to be loaded.
It may also contain a [`Content-Security-Policy`](Web-HTTP-Guides-CSP--5295cefa75.md) header that is enforced while processing the early hint.

A server might send multiple `103` responses, for example, following a redirect.
Browsers only process the first early hints response, and this response must be discarded if the request results in a cross-origin redirect.

> [!NOTE]
> For compatibility and security reasons, it is recommended to [only send HTTP `103 Early Hints` responses over HTTP/2 or later](https://www.rfc-editor.org/info/rfc8297/#section-3) unless the client is known to handle informational responses correctly.
>
> Most browsers limit support to HTTP/2 or later for this reason. See [browser compatibility](#browser_compatibility) below.
> Despite this, the examples below use HTTP/1.1-style notation as per usual convention.

## Syntax

```http
103 Early Hints
```

## Examples

### Preconnect example

The following `103` early hint response shows an early hint response where the server indicates that the client might want to preconnect to a particular origin (`https://cdn.example.com`).
Just like the HTML [`rel=preconnect`](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) attribute, this is a hint that the page is likely to need resources from the target resource's origin, and that the browser may improve the user experience by preemptively initiating a connection to that origin.

```http
103 Early Hint
Link: <https://cdn.example.com>; rel=preconnect, <https://cdn.example.com>; rel=preconnect; crossorigin
```

This example preconnects to `https://cdn.example.com` twice:

- The first connection would be used for loading resources that can be fetched without CORS, such as images.
- The second connection includes the [`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute and would be used for loading [CORS](Web-HTTP-Guides-CORS--171fb169f5.md)-protected resources, such as fonts.

CORS-protected resources must be fetched over a completely separate connection. If you only need one type of resource from an origin then you only need to preconnect once.

Subsequently the server sends the final response.
This includes a crossorigin font preload and an `<img>` loaded from the additional origin.

```http
200 OK
Content-Type: text/html

<!doctype html>
...
<link rel="preload" href="https://cdn.example.com/fonts/my-font.woff2" as="font" type="font/woff2" crossorigin>
...
<img src="https://cdn.example.com/images/image.jpg" alt="">
...
```

### Preload example

The following `103` early hint response indicates a stylesheet `style.css` might be needed by the final response.

```http
103 Early Hint
Link: </style.css>; rel=preload; as=style
```

Subsequently the server sends the final response.
This includes a link to the stylesheet, which may already have been preloaded from the early hint.

```http
200 OK
Content-Type: text/html

<!doctype html>
...
<link rel="stylesheet" rel="preload" href="style.css" />
...
```

### Early hint response with CSP

The following example shows the same early hint response but with a `Content-Security-Policy` header included.

```http
103 Early Hint
Content-Security-Policy: style-src: self;
Link: </style.css>; rel=preload; as=style
```

The early response restricts preloading to the same origin as the request.
The stylesheet will be preloaded if the origin matches.

The final response might set the CSP to `none`, as shown below.
The stylesheet has already been preloaded, but will not be used when rendering the page.

```http
200 OK
Content-Security-Policy: style-src: none;
Content-Type: text/html

<!doctype html>
...
<link rel="stylesheet" rel="preload" href="style.css" />
...
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/103)

## See also

- [Link](Web-HTTP-Reference-Headers-Link--1933920007.md)
- [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md)
- [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md)
- [`rel="preconnect"`](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) ([link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute)
- [`rel="preload"`](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) ([link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute)
- [`fetchpriority`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) ([link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute)
- [Early Hints update: How Cloudflare, Google, and Shopify are working together to build a faster Internet for everyone](https://blog.cloudflare.com/early-hints-performance/) from the Cloudflare blog
