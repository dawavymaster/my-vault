---
title: MDN — Viewport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Viewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4bd781892752712f6679a80d5aed96b39b6d70a7e2107dd6ee356a218b71dc12
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — Viewport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md) · [CSSOM view](../web-css/Web-CSS-Guides-CSSOM_view--bb376b7a69.md) · [Viewport concepts](../web-css/Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<object>` HTML external object element](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) · [<svg>](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Viewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/viewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/viewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In computer graphics, a **viewport** represents a polygonal (normally rectangular) area that is currently being viewed.

In web browser terms, it refers to the part of the document being viewed in the browser window (or on-screen, if the document is being viewed on a mobile browser or a desktop browser in full-screen mode). Content outside the viewport is not visible onscreen until scrolled into view.

The portion of the viewport that is currently visible is called the **[visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/visual%20viewport)**. This can be smaller than the layout viewport, such as when the user has pinched-zoomed. The [layout viewport](https://developer.mozilla.org/en-US/docs/Glossary/layout%20viewport) remains the same, but the visual viewport became smaller.

The visual viewport of an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md), or [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) element is the size of the inner width and height of the respective element, rather than the parent document. For content rendered inside the element, the visual viewport and layout viewport are the same.

## See also

- [Visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/Visual%20viewport)
- [Layout viewport](https://developer.mozilla.org/en-US/docs/Glossary/Layout%20viewport)
- [Viewport concepts](../web-css/Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)
- [CSSOM view](../web-css/Web-CSS-Guides-CSSOM_view--bb376b7a69.md) module
- [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md)
- [Viewport](https://en.wikipedia.org/wiki/Viewport) on Wikipedia
- [A tale of two viewports](https://www.quirksmode.org/mobile/viewports.html) (Quirksmode)
