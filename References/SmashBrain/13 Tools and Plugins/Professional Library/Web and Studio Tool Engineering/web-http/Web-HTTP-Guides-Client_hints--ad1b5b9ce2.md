---
title: MDN — HTTP Client hints
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Client_hints
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 030b829732723f8550cb7d63524ebf49adc23b68661dc8e8c41bb1523d89135b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1602
---

# MDN — HTTP Client hints

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`@media` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta http-equiv>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Client_hints) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/client_hints/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/client_hints/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Client hints** are a set of [HTTP request header](Web-HTTP-Reference-Headers--37f11ec82c.md) fields that a server can proactively request from a client to get information about the device, network, user, and user-agent-specific preferences.
The server can determine which resources to send, based on the information that the client chooses to provide.

The set of "hint" headers are listed in the topic [HTTP Headers](Web-HTTP-Reference-Headers--37f11ec82c.md) and [summarized below](#hint_types).

## Overview

1. When the browser first makes a request to load a webpage, it will send the [User-Agent](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) header to the server.
2. Additionally, it will send the server a default set of `Sec-CH-UA-*` headers; this set of hints are referred to as the [low entropy hints](#low_entropy_hints). An Android device, for example, would send something like this:

   ```http
   Sec-CH-UA: "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"
   Sec-CH-UA-Platform: "Android"
   Sec-CH-UA-Mobile: ?1
   ```

   These headers provide the following information:
   - [Sec-CH-UA](Web-HTTP-Reference-Headers-Sec-CH-UA--324e53bde5.md): The major browser version and other brands associated with it.
   - [Sec-CH-UA-Platform](Web-HTTP-Reference-Headers-Sec-CH-UA-Platform--81788002b4.md): The platform.
   - [Sec-CH-UA-Mobile](Web-HTTP-Reference-Headers-Sec-CH-UA-Mobile--860036d200.md): A boolean that indicates whether the browser is running on a mobile device (`?1`) or not (`?0`).

3. The server can announce that it supports client hints and request additional client hints using the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) response header, which contains a comma-delimited list of the additional headers it would like to receive in subsequent requests. For example:

   ```http
   Accept-CH: Sec-CH-UA-Model, Sec-CH-UA-Form-Factors
   ```

   The default set of headers is always sent; in this case, we've also requested:
   - [Sec-CH-UA-Model](Web-HTTP-Reference-Headers-Sec-CH-UA-Model--656b967ad6.md): The device model the platform is running on.
   - [Sec-CH-UA-Form-Factors](Web-HTTP-Reference-Headers-Sec-CH-UA-Form-Factors--a08b6f7d8f.md): The device's form factor(s), which indicate how the user interacts with the user-agent — the screen size, controls, etc.

4. If the browser is permitted, it will send the requested headers in all subsequent requests, until the browser or tab is closed. For example, our example Android phone might send the following updated headers with subsequent requests:

   ```http
   Sec-CH-UA: "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"
   Sec-CH-UA-Platform: "Android"
   Sec-CH-UA-Mobile: ?1
   Sec-CH-UA-Model: "Pixel 9"
   Sec-CH-UA-Form-Factors: "Mobile"
   ```

This approach is efficient in that the server only requests the information that it is able to usefully handle. It is also relatively "privacy-preserving", in that it is up to the client to decide what information it can safely share.

> [!NOTE]
> Client hints can also be specified in HTML using the [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element with the [`http-equiv`](../web-html/Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) attribute.
>
> ```html
> <meta http-equiv="Accept-CH" content="Width, Downlink, Sec-CH-UA" />
> ```

## Caching and Client Hints

Client hints that determine which resources are sent in responses should generally also be included in the affected response's [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header.
This ensures that a different resource is cached for every different value of the hint header.

```http
Vary: Accept, Width, ECT
```

You may prefer to omit specifying [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) or use some other strategy for client hint headers where the value changes a lot, as this effectively makes the resource uncacheable. (A new cache entry is created for every unique value.)
This applies in particular to network client hints like [Downlink](Web-HTTP-Reference-Headers-Downlink--ad02d3134f.md) and [RTT](Web-HTTP-Reference-Headers-RTT--fd24d12853.md).
For more information see [HTTP Caching > Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md).

## Hint life-time

A server specifies the client hint headers that it is interested in getting in the `Accept-CH` response header.
The user agent appends the requested client hint headers, or at least the subset that it wants to share with that server, to all subsequent requests in the current browsing session.

In other words, the request for a specific set of hints does not expire until the browser is shut down.

A server can replace the set of client hints it is interested in receiving by resending the `Accept-CH` response header with a new list.
For example, to stop requesting any hints it would send `Accept-CH` with an empty list.

> [!NOTE]
> The client hints set for a particular origin can also be cleared by sending a [Clear-Site-Data: \"clientHints\"](Web-HTTP-Reference-Headers-Clear-Site-Data--70550a8893.md) response header for a URL inside that origin.

## Low entropy hints

Client hints are broadly divided into high and low entropy hints.
The low entropy hints are those that don't give away much information that might be used to [fingerprint](../glossary/Glossary-Fingerprinting--9231530397.md) a user.
They may be sent by default on every client request, irrespective of the server `Accept-CH` response header, depending on the [permission policy](https://wicg.github.io/client-hints-infrastructure/#policy-controlled-features).
Low entropy hints are:

- [Save-Data](Web-HTTP-Reference-Headers-Save-Data--785e2bcc06.md),
- [Sec-CH-UA](Web-HTTP-Reference-Headers-Sec-CH-UA--324e53bde5.md),
- [Sec-CH-UA-Mobile](Web-HTTP-Reference-Headers-Sec-CH-UA-Mobile--860036d200.md), and
- [Sec-CH-UA-Platform](Web-HTTP-Reference-Headers-Sec-CH-UA-Platform--81788002b4.md).

## High entropy hints

The high entropy hints are those that have the potential to give away more information that can be used for user fingerprinting, and therefore are gated in such a way that the user agent can make a decision whether to provide them.
The decision might be based on user preferences, a permission request, or a [permission policy](https://wicg.github.io/client-hints-infrastructure/#policy-controlled-features).
All client hints that are not low entropy hints are considered high entropy hints.

## Critical client hints

A _critical client hint_ is one where applying the response may significantly change the rendered page, potentially in a way that is jarring or will affect usability, and therefore which must be applied before the content is rendered.
For example, `Sec-CH-Prefers-Reduced-Motion` is commonly treated as a critical hint, because it might markedly affect the behavior of animations, and because a user who chooses this preference needs it to be set.

A server can use the [Critical-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Critical-CH) response header along with `Accept-CH` to specify that an accepted client hint is also a critical client hint (a header in `Critical-CH` must also appear in `Accept-CH`).
User agents receiving a response with `Critical-CH` must check if the indicated critical headers were sent in the original request. If not, then the user agent will retry the request rather than render the page.
This approach ensures that client preferences set using critical client hints are always used, even if not included in the first request, or if the server configuration changes.

For example, in this case, the server tells a client via [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) that it accepts `Sec-CH-Prefers-Reduced-Motion`, and [Critical-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Critical-CH) is used to specify that `Sec-CH-Prefers-Reduced-Motion` is considered a critical client hint:

```http
HTTP/1.1 200 OK
Content-Type: text/html
Accept-CH: Sec-CH-Prefers-Reduced-Motion
Vary: Sec-CH-Prefers-Reduced-Motion
Critical-CH: Sec-CH-Prefers-Reduced-Motion
```

> [!NOTE]
> We've also specified `Sec-CH-Prefers-Reduced-Motion` in the [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header to indicate to the browser that the served content will differ based on this header value, even if the URL stays the same, so the browser shouldn't just use an existing cached response and instead should cache this response separately. Each header listed in the `Critical-CH` header should also be present in the `Accept-CH` and `Vary` headers.

As `Sec-CH-Prefers-Reduced-Motion` is a critical hint that was not in the original request, the client automatically retries the request — this time telling the server via `Sec-CH-Prefers-Reduced-Motion` that it has a user preference for reduced-motion animations.

```http
GET / HTTP/1.1
Host: example.com
Sec-CH-Prefers-Reduced-Motion: "reduce"
```

In summary, `Accept-CH` requests all values you'd like for the page, while `Critical-CH` requests only the subset of values you must have on-load to properly load the page.

## Hint types

### User agent client hints

User agent (UA) client hint headers allow a server to vary responses based on the user agent (browser), operating system, and device.
For a list of `Sec-CH-UA-*` headers, see [User agent client hints headers](Web-HTTP-Reference-Headers--37f11ec82c.md).

Client hints are available to web page JavaScript via the [User Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md).

> [!NOTE]
> Servers currently get most of the same information by parsing the [User-Agent](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md) header.
> For historical reasons this header contains a lot of largely irrelevant information, and information that might be used to identify a _particular user_.
> UA client hints provide a more efficient and privacy preserving way of getting the desired information.
> They are eventually expected to replace this older approach.

> [!NOTE]
> User-agent client hints are not available inside [fenced frames](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API) because they rely on [permissions policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) delegation, which could be used to leak data.

### User preference media features client hints

User Preference Media Features Client Hints allow a server to vary responses based on a user agent's preferences for [CSS media features](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) such as color scheme or reduced motion.
Headers include: [Sec-CH-Prefers-Reduced-Motion](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Motion--ac8960283b.md), [Sec-CH-Prefers-Color-Scheme](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Color-Scheme--8bee1ce82d.md).

### Device client hints

Device client hints allow a server to vary responses based on device characteristics including available memory and screen properties.
Headers include: [Sec-CH-Device-Memory](Web-HTTP-Reference-Headers-Sec-CH-Device-Memory--f96286e020.md), [Sec-CH-DPR](Web-HTTP-Reference-Headers-Sec-CH-DPR--f6b31a380f.md), [Sec-CH-Viewport-Height](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Height--f6816cec57.md), [Sec-CH-Viewport-Width](Web-HTTP-Reference-Headers-Sec-CH-Viewport-Width--850918502f.md).

### Network client hints

Network client hints allow a server to vary responses based on the user's choice, network bandwidth, and latency.
Headers include: [Save-Data](Web-HTTP-Reference-Headers-Save-Data--785e2bcc06.md), [Downlink](Web-HTTP-Reference-Headers-Downlink--ad02d3134f.md), [ECT](Web-HTTP-Reference-Headers-ECT--51aa6916a0.md), [RTT](Web-HTTP-Reference-Headers-RTT--fd24d12853.md).

## Using client hints for responsive design

It's possible to use client hints for responsive design, for example to detect whether a mobile device or tablet is rendering your site.

An Android phone would send the following default client hints:

```http
Sec-CH-UA: "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"
Sec-CH-UA-Platform: "Android"
Sec-CH-UA-Mobile: ?1
```

An Android tablet on the other hand would send the following:

```http
Sec-CH-UA: "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"
Sec-CH-UA-Platform: "Android"
Sec-CH-UA-Mobile: ?0
```

The [Sec-CH-UA-Mobile](Web-HTTP-Reference-Headers-Sec-CH-UA-Mobile--860036d200.md) header can be used to determine whether the device is a mobile device or not. For hardware-specific use cases, the device model name and form factor can be requested via the high-entropy [Sec-CH-UA-Model](Web-HTTP-Reference-Headers-Sec-CH-UA-Model--656b967ad6.md) and [Sec-CH-UA-Form-Factors](Web-HTTP-Reference-Headers-Sec-CH-UA-Form-Factors--a08b6f7d8f.md) hints.

For many responsive design needs, [media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) may be more convenient and flexible. However, there may be cases where you don't have control over the individual stylesheets of a site, and need to vary the stylesheet served based on the device signature or some kind of user preference. There are client hints that mirror some of the "user preference" media queries, such as [Sec-CH-Prefers-Color-Scheme](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Color-Scheme--8bee1ce82d.md), [Sec-CH-Prefers-Reduced-Motion](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Motion--ac8960283b.md), and [Sec-CH-Prefers-Reduced-Transparency](Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Transparency--3a0e03af6f.md).

## See also

- [Client Hints headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
- [`Vary` HTTP Header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)
- [Client Hints Infrastructure](https://wicg.github.io/client-hints-infrastructure/)
- [User Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md)
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) on developer.chrome.com (2020)
- [Migrate to User-Agent Client Hints](https://web.dev/articles/migrate-to-ua-ch) on web.dev (2021)
