---
title: MDN — Prefetch
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Prefetch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ef9ed85b317b3e9c2e281d3b0ef06e68ba19e8275ecf73f98ee534895a7f68c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 295
---

# MDN — Prefetch

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prerender](Glossary-Prerender--b20e851161.md) · [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) · [`rel="prefetch"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md) · [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Prefetch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/prefetch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/prefetch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Prefetching refers to the practice of speculatively fetching documents or subresources in the background for pages that the user is _likely_ to navigate to in the near future.
This can significantly reduce the load time for the prefetched page if the user does choose to navigate to it.
Prefetching might be used, for example, to fetch the page linked by a "Next" button or its subresources, or a link popup that a user hovers over, or search results.

## Resource prefetching

Resources should be prefetched based on how likely it is that they will be needed in a future navigation. Browsers can infer this automatically for some resources, such as the current URL in the address bar.

This can be done using [`<link rel="prefetch">`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md) (the [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) only handles document prefetches for navigations):

```html
<link rel="prefetch" href="next.html" />
```

## Document prefetching

Developers can provide hints to the browser of navigations that should be prefetched in a couple of different ways:

[`<link rel="prefetch">`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md):

```html
<link rel="prefetch" href="next.html" />
```

[Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) prefetch:

```html
<script type="speculationrules">
  {
    "prefetch": [
      {
        "source": "list",
        "urls": ["next.html"]
      }
    ]
  }
</script>
```

The Speculation Rules API handles document prefetches for navigations much better than `<link rel="prefetch">`; the former was designed specifically for that purpose whereas the latter has a number of limitations; see [`<link rel="prefetch">`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md) for details.

## DNS prefetching

[DNS prefetching](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/dns-prefetch) resolves domain names in advance, speeding up load times by reducing the time associated with domain lookup at request time.

```html
<link rel="dns-prefetch" href="https://example.com/" />
```

## See also

- [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md)
- Related glossary terms:
  - [Prerender](Glossary-Prerender--b20e851161.md)
- [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md)
