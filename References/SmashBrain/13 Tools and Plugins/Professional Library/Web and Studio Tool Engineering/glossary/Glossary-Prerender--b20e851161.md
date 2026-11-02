---
title: MDN — Prerender
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Prerender
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ffd42208ef8fb6e28e24e041b7e908e24c093a59ff06f6ff13d6fe3037ed6a88
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — Prerender

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prefetch](Glossary-Prefetch--4c7ac8b4d3.md) · [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) · [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Prerender) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/prerender/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/prerender/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Prerendering refers to the practice of speculatively [prefetching](Glossary-Prefetch--4c7ac8b4d3.md) and _rendering_ pages that the user is likely to navigate to in the near future (the browser renders the page in the background in what is effectively an invisible separate tab). Prerendering includes downloading a document's subresources and running associated JavaScript.

If the user then chooses to navigate to the page, display of its content can be near instant.

Prerendering might be used, for example, to fetch the page resources linked by a "Next" button, or a link popup that a user hovers over, or the likely page target of the URL being entered into the address bar. The following [speculation rules](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) could be included in the head of a document to hint to the browser that it should prerender `next.html` and `next2.html`, as either might reasonably be a target of the next navigation:

```html
<script type="speculationrules">
  {
    "prerender": [
      {
        "source": "list",
        "urls": ["next.html", "next2.html"]
      }
    ]
  }
</script>
```

Prerendering results in faster display time than prefetching and hence a better user experience, at the cost of more resources being consumed.

## See also

- [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md)
- Related glossary terms:
  - [Prefetch](Glossary-Prefetch--4c7ac8b4d3.md)
- [Prerender pages in Chrome for instant page navigations](https://developer.chrome.com/docs/web-platform/prerender-pages#prerendering-from-the-address-bar) on developer.chrome.com
- [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md)
