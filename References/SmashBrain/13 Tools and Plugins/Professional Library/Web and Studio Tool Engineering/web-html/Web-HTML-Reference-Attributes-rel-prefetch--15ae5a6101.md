---
title: MDN — `rel="prefetch"` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prefetch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3996714b17f57ecbf61fe96ab46f9d161c0164409fe3ecef084f1e477dbe2622
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 484
---

# MDN — `rel="prefetch"` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [`rel="preload"` HTML attribute value](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) · [`<link>` HTML external resource link element](Web-HTML-Reference-Elements-link--3d96bb0983.md) · [Accept header](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Cache-Control header](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prefetch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/prefetch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/prefetch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.link.rel.prefetch`

## Reference text

The **`prefetch`** keyword for the [`rel`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute of the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) element provides a hint to browsers that the user is likely to need the target resource for future navigations, and therefore the browser can likely improve the user experience by preemptively fetching and caching the resource. `<link rel="prefetch">` is used for same-site navigation resources, or for subresources used by same-site pages.

The result is kept in the HTTP cache on disk. Because of this it is useful for prefetching subresources, even if they are not used by the current page. You could also use it to prefetch the next document the user will likely visit on the site. However, as a result you need to be careful with headers — for example certain [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) headers could block prefetching (for example `no-cache` or `no-store`).

> [!NOTE]
> Because of such limitations, you are advised to use the [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) for document prefetches instead, where it is supported.

`<link rel="prefetch">` is functionally equivalent to a [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) call with a `priority: "low"` option set on it, except that the former will generally have an even lower priority, and it will have a [`Sec-Purpose: prefetch`](../web-http/Web-HTTP-Reference-Headers-Sec-Purpose--733961bb12.md) header set on the request. Note that in general browsers will give prefetch resources a lower priority than preload ones (e.g., requested via [`<link rel="preload">`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md)) — the current page is more important than the next.

The fetch request for a `prefetch` operation results in an HTTP request that includes the HTTP header [`Sec-Purpose: prefetch`](../web-http/Web-HTTP-Reference-Headers-Sec-Purpose--733961bb12.md). A server might use this header to change the cache timeouts for the resources, or perform other special handling.
The request will also include the [Sec-Fetch-Dest](../web-http/Web-HTTP-Reference-Headers-Sec-Fetch-Dest--6c2409483d.md) header with the value set to `empty`.

The [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) header in the request will match the value used for normal navigation requests. This allows the browser to find the matching cached resources following navigation.

## Examples

### Basic prefetch

```js
<link rel="prefetch" href="main.js" />
```

### Navigation and subresource prefetches

Prefetching can be used to fetch both HTML and sub-resources for a possible next navigation. A common use case is to have a website landing page that fetches more "heavy-weight" resources used by the rest of the site.

```html
<link rel="prefetch" href="/app/style.css" />
<link rel="prefetch" href="/landing-page" />
```

### The effects of cache partitioning

Many browsers now implement some form of [cache partitioning](https://developer.chrome.com/blog/http-cache-partitioning), which makes `<link rel="prefetch">` useless for resources intended for use by different top-level sites. This includes the main document when navigating cross-site. So, for example, the following prefetch:

```html
<link rel="prefetch" href="https://news.example/article" />
```

Would not be accessible from `https://aggregator.example/`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prefetch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prefetch)

## See also

- [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md) for a comparison of `<link rel="prefetch">` and other similar performance improvement features.
