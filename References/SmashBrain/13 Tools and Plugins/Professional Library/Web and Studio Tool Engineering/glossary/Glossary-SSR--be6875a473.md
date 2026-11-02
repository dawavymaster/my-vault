---
title: MDN — Server-side rendering (SSR)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/SSR
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eef7cc8df861bf2fe8639644d17cf8073afa36cc77c460bcf427eeb98968afeb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 367
---

# MDN — Server-side rendering (SSR)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CDN](Glossary-CDN--86c95fcbcc.md) · [Client-side rendering (CSR)](Glossary-CSR--036c96fc52.md) · [Static site generator (SSG)](Glossary-SSG--5e6eec6858.md) · [Introduction to client-side frameworks](../learn_web_development/Learn_web_development-Core-Frameworks_libraries-Introduction--9a2f455b64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/SSR) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ssr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ssr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Server-side rendering** (SSR) refers to the practice of generating HTML content on the server and sending it to the client. SSR is opposed to [client-side rendering](Glossary-CSR--036c96fc52.md), where the client generates the HTML content using JavaScript. Both techniques are not mutually exclusive and can be used together in the same application.

A [static site](Glossary-SSG--5e6eec6858.md) can be considered as SSR (and can be generated using SSR infrastructure), but there are nuanced differences. Content of a static site is generated at build time, not at request time. Static sites often do not need to be deployed on a server at all, and can be served from a [CDN](Glossary-CDN--86c95fcbcc.md).

The SSR/CSR distinction is more meaningful for sites with dynamic content, for example live-updating or user-specific content. In these cases, for every request, the server generates the HTML content on-the-fly because it is unrealistic to pregenerate every possible page. The HTML file contains near-complete page content, and any JavaScript asset is only to enable interactivity.

Benefits of SSR include:

- Accessibility: the page is (somewhat) usable without JavaScript, for example if Internet is slow, the user has disabled JavaScript, or the browser is old and JavaScript fails to run. However, any interactivity or client-side logic will not work.
- Crawler-friendliness: search engines, social media crawlers, and other bots can easily read the content without needing to execute JavaScript. Note that major search engines are capable of executing JavaScript so pure CSR sites can still be indexed, but social media crawlers usually cannot.
- Performance: the server can know ahead-of-time what content is needed and can fetch all necessary data at once, compared to CSR where the client is often only aware of further dependencies when it renders the initial page, causing a waterfall of requests.

Both SSR and CSR have their performance tradeoffs, and a mix of SSR and CSR can be used to combine the benefits of both techniques. For example, the server can generate a page skeleton with empty placeholders, and the client can fetch additional data and update the page as needed.

## See also

- [Introduction to client-side frameworks > server-side rendering](../learn_web_development/Learn_web_development-Core-Frameworks_libraries-Introduction--9a2f455b64.md)
- [Server-side scripting](https://en.wikipedia.org/wiki/Server-side_scripting) on Wikipedia
- [Client-side rendering](Glossary-CSR--036c96fc52.md)
- [Static site generator](Glossary-SSG--5e6eec6858.md)
- [Single-page application](https://developer.mozilla.org/en-US/docs/Glossary/SPA)
