---
title: MDN — Service-Worker-Navigation-Preload header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Navigation-Preload
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6716ae5a7fdcd1dd53b12c9aa61b3e474264ba5589adc2b36ee243719e7fcb1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — Service-Worker-Navigation-Preload header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigationPreloadManager](../web-api/Web-API-NavigationPreloadManager--4ffc939b95.md) · [NavigationPreloadManager: setHeaderValue() method](../web-api/Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Navigation-Preload) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/service-worker-navigation-preload/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/service-worker-navigation-preload/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Service-Worker-Navigation-Preload`

## Reference text

The HTTP **`Service-Worker-Navigation-Preload`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) indicates that the request was the result of a [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) operation made during service worker navigation preloading.
It allows a server to respond with a different resource than for a normal `fetch()`.

If a different response may result from setting this header, the server must include a [Vary: Service-Worker-Navigation-Preload](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header in responses to ensure that different responses are cached.

For more information see [NavigationPreloadManager.setHeaderValue()](../web-api/Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md) (and [NavigationPreloadManager](../web-api/Web-API-NavigationPreloadManager--4ffc939b95.md)).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Service-Worker-Navigation-Preload: <value>
```

## Directives

- `<value>`
  - : An arbitrary value that indicates what data should be sent in the response to the preload request.
    This defaults to `true`.
    It may be set to any other string value in the service worker, using [NavigationPreloadManager.setHeaderValue()](../web-api/Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md).

## Examples

### Service worker navigation preloading headers

The following request header is sent by default in navigation preload requests:

```http
Service-Worker-Navigation-Preload: true
```

The service worker can set a different header value using [NavigationPreloadManager.setHeaderValue()](../web-api/Web-API-NavigationPreloadManager-setHeaderValue--429fbcb57e.md).
For example, in order to request that a fragment of the requested resource be returned in JSON format, the value could be set with the string `json_fragment1`.

```http
Service-Worker-Navigation-Preload: json_fragment1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Navigation-Preload)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Navigation-Preload)

## See also

- [HTTP Caching: Vary](Web-HTTP-Guides-Caching--c7a858d8c2.md) and [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) header
- [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md)
