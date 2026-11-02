---
title: MDN — DOMHighResTimeStamp
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMHighResTimeStamp
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 450447b866fe5335a94afb6bf84248c623e4d13533e7209240dc0826e7437468
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 341
---

# MDN — DOMHighResTimeStamp

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Performance: now() method](Web-API-Performance-now--d52a9670c0.md) · [Performance: timeOrigin property](Web-API-Performance-timeOrigin--5950c71a45.md) · [Cross-Origin-Embedder-Policy (COEP) header](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) · [Cross-Origin-Opener-Policy (COOP) header](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMHighResTimeStamp) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domhighrestimestamp/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domhighrestimestamp/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/hr-time/#dom-domhighrestimestamp`

## Reference text

The **`DOMHighResTimeStamp`** type is a `double` and is used to store a time value in milliseconds.

This type can be used to describe a discrete point in time or a time interval (the difference in time between two discrete points in time). The starting time can be either a specific time determined by the script for a site or app, or the [time origin](Web-API-Performance-timeOrigin--5950c71a45.md).

The fractional part of the value represents fractions of a millisecond. The type itself does not guarantee a particular resolution or accuracy. The effective resolution depends on the API that produces the value, hardware and software constraints, and browser security and privacy protections.

## Security requirements

The `DOMHighResTimeStamp` type does not itself apply timer rounding to values supplied by script. Whether an API rounds these values depends on the API. Values calculated from clock readings also need not be multiples of the clock's rounding interval.

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), browsers coarsen clock readings based on the cross-origin isolation status of the context. For APIs that use its [coarsen time algorithm](https://w3c.github.io/hr-time/#dfn-coarsen-time), the High Resolution Time specification specifies the following resolutions, or a coarser implementation-defined resolution:

- Cross-origin-isolated contexts: 0.005 ms
- Non-cross-origin-isolated contexts: 0.1 ms

Browsers may also add jitter, for example by randomizing when the reported time advances to the next rounding interval. These resolutions are not accuracy guarantees. See the documentation for the API that produces the value for its precision requirements.

Cross-origin isolate your site using the [Cross-Origin-Opener-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) and
[Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) headers:

```http
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

These headers ensure a top-level document does not share a browsing context group with
cross-origin documents. COOP process-isolates your document and potential attackers
can't access to your global object if they were opening it in a popup, preventing a set
of cross-origin attacks dubbed [XS-Leaks](https://github.com/xsleaks/xsleaks).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMHighResTimeStamp)

## See also

- [`performance.now()`](Web-API-Performance-now--d52a9670c0.md)
- [`performance.timeOrigin`](Web-API-Performance-timeOrigin--5950c71a45.md)
