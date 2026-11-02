---
title: MDN — 300 Multiple Choices
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/300
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3a47c834c2a2c42938900dac2cb91d47b7edb1ff4724d8f7a7f52606cc9e683
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 325
---

# MDN — 300 Multiple Choices

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Language header](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/300) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/300/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/300/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://httpwg.org/specs/rfc9110.html#status.300`

## Reference text

The HTTP **`300 Multiple Choices`** [redirection response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that the request has more than one possible response.
The user-agent or the user should choose one of them.

> [!NOTE]
> In [agent-driven content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md), a client and server collaboratively decide the best variant of a given resource when the server has multiple variants.
> Most clients lack a method for automatically choosing from responses, and the additional round-trips slow down client-server interaction.
> [Server-driven content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) is far more common, where a server chooses the most appropriate resource for the client based on the request headers ([Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md), [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), etc.).

The server should include content in the response that contains a list of resource metadata and URIs from which the user or user agent can choose.
The format of the content is implementation-specific, but should be easily parsed by the user agent (such as HTML or JSON).

If the server has a preferred choice that the client should request, it can include it in a [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header.

## Status

```http
300 Multiple Choices
```

## Examples

### 300 response with list of resources

The following example demonstrates a Transparent Content Negotiation request-response exchange.
An Apache server offers multiple variants of a resource defined in a [type map](https://httpd.apache.org/docs/trunk/mod/mod_negotiation.html#typemaps); `index.html.en` for a resource in English, and `index.html.fr` for a French version:

```http
URI: index.html.en
Content-Language: en

URI: index.html.fr
Content-Language: fr
```

A `Negotiate: trans` request header indicates that the client wants to use TCN to choose a resource.
Poor browser support for this mechanism means a user agent such as curl must be used instead:

```bash
 curl -v -H "Negotiate: trans" http://localhost/index
```

This produces the following request:

```http
GET /index HTTP/1.1
Host: localhost
User-Agent: curl/8.7.1
Accept: */*
Negotiate: trans
```

We receive a `300` response with details of different representations of the requested resource:

```http
HTTP/1.1 300 Multiple Choices
Date: Fri, 30 Aug 2024 09:21:48 GMT
Server: Apache/2.4.59 (Unix)
Alternates: {"index.html.en" 1 {type text/html} {language en} {length 48}}, {"index.html.fr" 1 {type text/html} {language fr} {length 45}}
Vary: negotiate,accept-language
TCN: list
Content-Length: 419
Content-Type: text/html; charset=iso-8859-1

<html><head>
<title>300 Multiple Choices</title>
</head><body>
<h1>Multiple Choices</h1>
Available variants:
<ul>
<li><a href="index.html.en">index.html.en</a> , type text/html, language en</li>
<li><a href="index.html.fr">index.html.fr</a> , type text/html, language fr</li>
</ul>
</body></html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/300)

## See also

- [Redirections in HTTP](Web-HTTP-Guides-Redirections--b80dfea8ec.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [301 Moved Permanently](Web-HTTP-Reference-Status-301--b2f5527e40.md)
- [302 Found](Web-HTTP-Reference-Status-302--561a33214d.md) temporary redirect
- [308 Permanent Redirect](Web-HTTP-Reference-Status-308--7765e19823.md)
- [506 Variant Also Negotiates](Web-HTTP-Reference-Status-506--4a69b9ad9d.md)
- [Apache Server Negotiation Algorithm](https://httpd.apache.org/docs/current/en/content-negotiation.html#algorithm)
- [RFC 2295](https://www.rfc-editor.org/rfc/rfc2295.html)
