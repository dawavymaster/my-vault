---
title: MDN — Using dns-prefetch
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/dns-prefetch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 412e1c811611043f0d4dce7c169b92f9f8ad144ac128cacaf1cd6b7275a4f779
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 682
---

# MDN — Using dns-prefetch

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [HTML attribute reference](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [`rel` HTML attribute](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) · [`rel="preconnect"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) · [`<head>` HTML document metadata (header) element](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/dns-prefetch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/dns-prefetch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/dns-prefetch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**`DNS-prefetch`** is an attempt to resolve domain names before resources get requested. This could be a file loaded later or link target a user tries to follow.

## Why use dns-prefetch?

When a browser requests a resource from a (third party) server, that [cross-origin](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)'s domain name must be resolved to an IP address before the browser can issue the request. This process is known as DNS resolution. While DNS caching can help to reduce this latency, DNS resolution can add significant latency to requests. For websites that open connections to many third parties, this latency can significantly reduce loading performance.

`dns-prefetch` helps developers mask DNS resolution latency. The [HTML `<link>` element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) offers this functionality by way of a [`rel` attribute](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) value of `dns-prefetch`. The [cross-origin](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) domain is then specified in the [href attribute](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md):

## Syntax

```html
<link rel="dns-prefetch" href="https://fonts.googleapis.com/" />
```

## Examples

```html
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width" />
    <link rel="dns-prefetch" href="https://fonts.googleapis.com/" />
    <!-- and all other head elements -->
  </head>
  <body>
    <!-- your page content -->
  </body>
</html>
```

You should place `dns-prefetch` hints in the [`<head>` element](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) any time your site references resources on cross-origin domains, but there are some things to keep in mind.

## Best practices

There are 3 main things to keep in mind:

**For one**, `dns-prefetch` is only effective for DNS lookups on [cross-origin](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) domains, so avoid using it to point to your site or domain. This is because the IP behind your site's domain will have already been resolved by the time the browser sees the hint.

**Second**, it's also possible to specify `dns-prefetch` (and other resources hints) as an [HTTP header](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) by using the [HTTP Link field](../web-http/Web-HTTP-Reference-Headers-Link--1933920007.md):

```http
Link: <https://fonts.googleapis.com/>; rel=dns-prefetch
```

**Third**, while `dns-prefetch` only performs a DNS lookup, [`preconnect`](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) establishes a connection to a server. This process includes DNS resolution, as well as establishing the TCP connection, and performing the [TLS](../glossary/Glossary-TLS--e0a20952b0.md) handshake—if a site is served over HTTPS. Using `preconnect` provides an opportunity to further reduce the perceived latency of [cross-origin requests](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md). You can use it as an [HTTP header](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) by using the [HTTP Link field](../web-http/Web-HTTP-Reference-Headers-Link--1933920007.md):

```http
Link: <https://fonts.googleapis.com/>; rel=preconnect
```

or via the [HTML `<link>` element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md):

```html
<link rel="preconnect" href="https://fonts.googleapis.com/" crossorigin />
```

> [!NOTE]
> If a page needs to make connections to many third-party domains, preconnecting them all is counterproductive. The `preconnect` hint is best used for only the most critical connections. For the others, just use `<link rel="dns-prefetch">` to save time on the first step — the DNS lookup.

The logic behind pairing these hints is because support for dns-prefetch is better than support for preconnect. Browsers that don't support preconnect will still get some added benefit by falling back to dns-prefetch. Because this is an HTML feature, it is very fault-tolerant. If a non-supporting browser encounters a dns-prefetch hint—or any other resource hint—your site won't break. You just won't receive the benefits it provides.

Some resources such as fonts are loaded in anonymous mode. In such cases you should set the [crossorigin](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute with the preconnect hint. If you omit it, the browser will only perform the DNS lookup.

## See also

- [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)
- [HTML attribute: rel](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
- [HTML rel attribute: preconnect](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md)
- [crossorigin](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)
- [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- [HTTP header Link](../web-http/Web-HTTP-Reference-Headers-Link--1933920007.md)
