---
title: MDN — 506 Variant Also Negotiates
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/506
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc4ac65b7e2bc076c8526466c63cd13003f7c690950ddb6556b81a1f9ae8315a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
---

# MDN — 506 Variant Also Negotiates

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Language header](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [300 Multiple Choices](Web-HTTP-Reference-Status-300--fe30794142.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/506) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/506/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/506/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc2295/#section-8.1`

## Reference text

The HTTP **`506 Variant Also Negotiates`** [server error response](Web-HTTP-Reference-Status--c471266999.md) status code is returned during content negotiation when there is recursive loop in the process of selecting a resource.

[Agent-driven content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) enables a client and server to collaboratively decide the best variant of a given resource when the server has multiple variants.
A server sends a `506` status code due to server misconfiguration that results in circular references when creating responses.

Lack of standardization of how clients automatically choose from responses, and the additional round-trips that slow down client-server interaction mean this mechanism is rarely used.
[Server-driven content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) is far more common, where a server directly chooses the most appropriate resource for the client based on the request headers ([Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md), [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), etc.).

## Status

```http
506 Variant Also Negotiates
```

## Examples

### Resource with variants

In the following example, a client requests a page in the `fr` locale using the [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) header.
This can be performed using curl:

```bash
curl  -H "Negotiate: trans" -H "Accept-Language: fr;" http://example.com/index
```

This produces the following request:

```http
GET /index HTTP/1.1
Host: example.com
User-Agent: curl/8.7.1
Accept: */*
Negotiate: trans
Accept-Language: fr
```

Due to server misconfiguration, the variant response for `fr` points to a [type map](https://httpd.apache.org/docs/trunk/mod/mod_negotiation.html#typemaps) which itself causes transparent negotiation to be performed.
The server may detect this condition by the presence of a `TCN` header in a choice response before it is sent:

```http
HTTP/1.1 506 Variant Also Negotiates
Date: Mon, 22 Jul 2024 10:00:00 GMT
Server: Apache/2.4.41 (Unix)
Content-Type: text/html; charset=UTF-8
Content-Length: 233
TCN: list
Vary: negotiate,accept-language
Alternates: {"index.html.en" 1 {type text/html} {language en} {length 48}}, {"another-map.html.fr.map" 1 {type text/html} {language fr} {length 45}}}}

<html>
<head>
  <title>506 Variant Also Negotiates</title>
</head>
<body>
  <h1>Variant Also Negotiates</h1>
  <p>A variant for the requested resource is itself a negotiable resource. This indicates a configuration error.</p>
</body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/506)

## See also

- [300 Multiple Choices](Web-HTTP-Reference-Status-300--fe30794142.md)
- [RFC 2295](https://www.rfc-editor.org/rfc/rfc2295.html)
- [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [Content Negotiation](https://httpd.apache.org/docs/2.4/content-negotiation.html) in Apache HTTP Server documentation
- [Apache httpd `mod_negotiation.c` source](https://github.com/apache/httpd/blob/6a2433cb3fbc30c8a55f450a046e4b0f69e73143/modules/mappers/mod_negotiation.c#L2687-L2691) showing conditions that trigger `HTTP_VARIANT_ALSO_VARIES` response.
