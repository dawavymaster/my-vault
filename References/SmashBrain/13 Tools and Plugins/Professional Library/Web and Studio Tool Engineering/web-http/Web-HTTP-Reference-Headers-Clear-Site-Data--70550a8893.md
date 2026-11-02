---
title: MDN — Clear-Site-Data header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72fc588c029357d9e15c8f4f0f320b0a0680ce5a9e1af8b07695ac488727d18d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 652
---

# MDN — Clear-Site-Data header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [File and Directory Entries API](../web-api/Web-API-File_and_Directory_Entries_API--41e40f50c8.md) · [IDBFactory: deleteDatabase() method](../web-api/Web-API-IDBFactory-deleteDatabase--d5e86379f5.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP Client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Cache-Control header](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/clear-site-data/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/clear-site-data/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Clear-Site-Data`

## Reference text

*[secure context required]*

The HTTP **`Clear-Site-Data`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) sends a signal to the client that it should remove all browsing data of certain types (cookies, storage, cache) associated with the requesting website.
It allows web developers to have more control over the data stored by browsers for their origins.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
// Single directive
Clear-Site-Data: "cache"

// Multiple directives (comma separated)
Clear-Site-Data: "cache", "cookies"

// Wild card
Clear-Site-Data: "*"
```

## Directives

> [!NOTE]
> All directives must comply with the [quoted-string grammar](https://datatracker.ietf.org/doc/html/rfc7230#section-3.2.6). A directive that does not include the double quotes is invalid.

- `"cache"`
  - : The server signals that the client should remove locally cached data (the browser cache, see [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md)) for the origin of the response URL.
    Depending on the browser, this might also clear out things like pre-rendered pages, [backwards-forwards cache](../glossary/Glossary-bfcache--a2bd9f1ffa.md), script caches, WebGL shader caches, or address bar suggestions.

- `"clientHints"` *[experimental]*
  - : Indicates that the server will remove all [client hints](Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) (requested via [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH)) stored for the origin of the response URL.

    > [!NOTE]
    > In browsers that support the `"clientHints"` data type, client hints are also cleared when the `"cache"`, `"cookies"`, or `"*"` types are specified. `"clientHints"` is therefore only needed when none of those other types are specified.

- `"cookies"`
  - : The server signals that the client should remove all cookies for the origin of the response URL. HTTP authentication credentials are also cleared out. This affects the entire registered domain, including subdomains. So `https://example.com` as well as `https://stage.example.com`, will have cookies cleared.

- `"executionContexts"` *[experimental]*
  - : The server signals that the client should reload all browsing contexts for the origin of the response ([Location.reload](https://developer.mozilla.org/en-US/docs/Web/API/Location/reload)).

- `"prefetchCache"` *[experimental]* [Upstream template: non-standard_inline]
  - : Used to clear [speculation rules](https://developer.mozilla.org/en-US/docs/Web/API/Speculation%20Rules%20API) prefetches that are scoped to the referrer origin.

- `"prerenderCache"` *[experimental]* [Upstream template: non-standard_inline]
  - : Used to clear [speculation rules](https://developer.mozilla.org/en-US/docs/Web/API/Speculation%20Rules%20API) prerenders that are scoped to the referrer origin.

- `"storage"`
  - : The server signals that the client should remove all DOM storage for the origin of the response URL. This includes storage mechanisms such as:
    - localStorage (executes `localStorage.clear`),
    - sessionStorage (executes `sessionStorage.clear`),
    - IndexedDB (for each database execute [IDBFactory.deleteDatabase](../web-api/Web-API-IDBFactory-deleteDatabase--d5e86379f5.md)),
    - Service worker registrations (for each service worker registration, execute [ServiceWorkerRegistration.unregister](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/unregister)),
    - Web SQL databases (deprecated),
    - [FileSystem API data](../web-api/Web-API-File_and_Directory_Entries_API--41e40f50c8.md),
    - Plugin data (Flash via [`NPP_ClearSiteData`](https://wiki.mozilla.org/NPAPI:ClearSiteData)).

- `"*"` (wildcard)
  - : The server signals that the client should clear all types of data for the origin of the response. If more data types are added in future versions of this header, they will also be covered by it.

## Examples

### Sign out of a website

If a user signs out of your website or service, you might want to remove locally stored data, including any prefetched or prerendered content for [speculated navigations](https://developer.mozilla.org/en-US/docs/Web/API/Speculation%20Rules%20API).
To do this, add the `Clear-Site-Data` header to the page that confirms the logging out from the site has been accomplished successfully (`https://example.com/logout`, for example):

```http
Clear-Site-Data: "cache", "cookies", "storage", "executionContexts", "prefetchCache", "prerenderCache"
```

### Clearing cookies

If this header is delivered with the response at `https://example.com/clear-cookies`, all cookies on the same domain `https://example.com` and any subdomains (like `https://stage.example.com`, etc.), will be cleared out.

```http
Clear-Site-Data: "cookies"
```

### Clearing speculations

If this header is delivered with the response at `https://example.com/change-state.json`, all [speculated navigations](https://developer.mozilla.org/en-US/docs/Web/API/Speculation%20Rules%20API) prerenders on the same domain `https://example.com` and any subdomains (such as `https://stage.example.com`), will be cleared.

```http
Clear-Site-Data: "prerenderCache"
```

To clear both prefetch and prerender speculations, both `prefetchCache` and `prerenderCache` must be sent:

```http
Clear-Site-Data: "prefetchCache", "prerenderCache"
```

There are cases where clearing one or the other, or both, is appropriate.

For example, a client-side rendered application that pulls in data from JavaScript might use `prerenderCache` on state change to discard the prerendered pages, but keep the prefetched HTML to use when the page is rendered (or prerendered again).

On the other hand, if the prefetched HTML document contains stale data but the corresponding prerendered page is set up to refresh the data when it is displayed, you may not need to use `prerenderCache` but you probably will want to use the `prefetchCache` directive: so that the stale HTML isn't used in a future prerender.

Finally, if the prefetched HTML document contains stale data, and also does not refresh stale content on prerendered pages, then specifying both `prefetchCache` and `prerenderCache` is most appropriate.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data)

## See also

- [Cache-Control](Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md)
