---
title: MDN — `rel="noopener"` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noopener
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25cf104c0c70cc5726f71170a62f276c218d19ae138c92a6ef23117d02747b55
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — `rel="noopener"` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: opener property](../web-api/Web-API-Window-opener--18af04cafb.md) · [`rel` HTML attribute](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) · [`<a>` HTML anchor element](Web-HTML-Reference-Elements-a--07936cb586.md) · [`<area>` HTML image map area element](Web-HTML-Reference-Elements-area--c7ff5b173a.md) · [`<form>` HTML form element](Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noopener) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/noopener/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/noopener/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `['html.elements.a.rel.noopener', 'html.elements.area.rel.noopener']`

## Reference text

The **`noopener`** keyword for the [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) attribute of the [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), and [form](Web-HTML-Reference-Elements-form--e617bd7006.md) elements instructs the browser to navigate to the target resource without granting the new browsing context access to the document that opened it — by not setting the [Window.opener](../web-api/Web-API-Window-opener--18af04cafb.md) property on the opened window (it returns `null`).

This is especially useful when opening untrusted links, in order to ensure they cannot tamper with the originating document via the [Window.opener](../web-api/Web-API-Window-opener--18af04cafb.md) property (see [About rel=noopener](https://mathiasbynens.github.io/rel-noopener/) for more details), while still providing the `Referer` HTTP header (unless `noreferrer` is used as well).

Note that when `noopener` is used, nonempty target names other than `_top`, `_self`, and `_parent` are all treated like `_blank` in terms of deciding whether to open a new window/tab.

> [!NOTE]
> Setting `target="_blank"` on `<a>`, `<area>` and `<form>` elements implicitly provides the same `rel` behavior as setting `rel="noopener"` which does not set `window.opener`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noopener)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noopener)
