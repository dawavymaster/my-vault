---
title: MDN — Layout viewport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Layout_viewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bafeaa7b08841888182272b7bd55e42e8f847099eb8d8116c62bd3946bdba7be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — Layout viewport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](Glossary-Viewport--80a2af57d9.md) · [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md) · [CSSOM view](../web-css/Web-CSS-Guides-CSSOM_view--bb376b7a69.md) · [Viewport concepts](../web-css/Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Layout_viewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/layout_viewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/layout_viewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **layout viewport** is the [viewport](Glossary-Viewport--80a2af57d9.md) into which the browser draws a web page. Essentially, it represents what is available to be seen, whereas the [visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/visual%20viewport) represents the currently visible portion of the layout viewport, the currently visible subsection of the layout viewport that is currently visible on the user's display device.

This becomes important, for example, on mobile devices, where a pinching gesture can usually be used to zoom in and out on a site's contents. The rendered document doesn't change in any way, so the layout viewport remains the same as the user adjusts the zoom level. Instead, the visual viewport is updated to indicate the area of the page that they can see.

## See also

- [Viewport](Glossary-Viewport--80a2af57d9.md)
- [Visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/Visual%20viewport)
- [Viewport concepts](../web-css/Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)
- [CSSOM view](../web-css/Web-CSS-Guides-CSSOM_view--bb376b7a69.md) module
- [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md)
- [Viewport](https://en.wikipedia.org/wiki/Viewport) on Wikipedia
- [A tale of two viewports](https://www.quirksmode.org/mobile/viewports.html) (Quirksmode)
