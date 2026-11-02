---
title: MDN — Hash routing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Hash_routing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2687bcc1597f05896c08bc5430907ff06887b2bdfb2b760f9836d89fdcedc5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 288
---

# MDN — Hash routing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](Glossary-bfcache--a2bd9f1ffa.md) · [History: pushState() method](../web-api/Web-API-History-pushState--0aca46369f.md) · [History: replaceState() method](../web-api/Web-API-History-replaceState--d480054be2.md) · [History API](../web-api/Web-API-History_API--cb1219a339.md) · [PopStateEvent](../web-api/Web-API-PopStateEvent--b4d657311d.md) · [URI fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Hash_routing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/hash_routing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/hash_routing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Hash routing** is a client-side technique used in single-page applications (SPAs) to manage navigation and state changes without reloading the entire page.

## Historical context

Early SPAs could not change the [path](../web-uri/Web-URI-Reference-Path--bc2351c14b.md) part of the URL without reloading the page. To work around this, developers used **hash-based SPA routing**, which stores the route in the "[fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md)", the part of the URL that follows the symbol `#`. Common patterns included `#/profile` and `#!/profile`. Applications continually checked [`window.location.hash`](https://developer.mozilla.org/en-US/docs/Web/API/Location/hash) (or listened for the [`hashchange`](https://developer.mozilla.org/en-US/docs/Web/API/Window/hashchange_event) event when it was supported later) to detect fragment changes during user navigation; the SPA then updated the view whenever the fragment changed.

## Limitations

Though this approach needed no server setup, it had limitations: [back/forward](Glossary-bfcache--a2bd9f1ffa.md) support was limited, pages with hash-based URLs were not indexed properly (search engines ignored the fragment), and the resulting URLs were considered messy.

Hash-based routing is now considered a legacy technique. It is used, if at all, only as a fallback for very old browsers or for static hosts where server-side routing cannot be configured.

## Modern alternatives

By 2012, all major browsers (Chrome 5, Safari 5, Firefox 4) supported the [History API](../web-api/Web-API-History_API--cb1219a339.md). SPAs could now call [`pushState()`](../web-api/Web-API-History-pushState--0aca46369f.md), [`replaceState()`](../web-api/Web-API-History-replaceState--d480054be2.md), and the [`popstate`](../web-api/Web-API-PopStateEvent--b4d657311d.md) event to manipulate the browser's history stack, switch to paths such as `/profile` directly, and update the view without a full reload. This also allowed for cleaner URLs without hash fragments.
