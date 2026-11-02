---
title: MDN — HTMLEmbedElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5180a83186c90526bf7eeed6307023f903f882ec515e95a05d948ee7c4102945
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — HTMLEmbedElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [`<embed>` HTML embed external content element](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlembedelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlembedelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLEmbedElement`

## Reference text

The **`HTMLEmbedElement`** interface provides special properties (beyond the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) elements.

> [!NOTE]
> This topic describes the `HTMLEmbedElement` interface as defined in the standard. It does not address earlier, non-standardized version of the interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLEmbedElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/align) *[deprecated]*
  - : A string representing an enumerated property indicating alignment of the element's contents with respect to the surrounding context. The possible values are `"left"`, `"right"`, `"center"`, and `"justify"`.
- [HTMLEmbedElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/height)
  - : A string reflecting the [`height`](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) HTML attribute, containing the displayed height of the resource.
- [HTMLEmbedElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/name) *[deprecated]*
  - : A string representing the name of the embedded object.
- [HTMLEmbedElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/src)
  - : A string that reflects the [`src`](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) HTML attribute, containing the address of the resource.
- [HTMLEmbedElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/type)
  - : A string that reflects the [`type`](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) HTML attribute, containing the type of the resource.
- [HTMLEmbedElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/width)
  - : A string that reflects the [`width`](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) HTML attribute, containing the displayed width of the resource.

## Instance methods

_Also inherits methods from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLEmbedElement.getSVGDocument()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/getSVGDocument)
  - : Returns the embedded SVG as a [Document](Web-API-Document--50ea3a2869.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement)

## See also

- The HTML element implementing this interface: [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)
