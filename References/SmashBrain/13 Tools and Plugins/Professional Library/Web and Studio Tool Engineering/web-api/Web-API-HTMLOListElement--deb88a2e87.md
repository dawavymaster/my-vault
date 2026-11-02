---
title: MDN — HTMLOListElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72fb90bbfb98c19519a4efea658a61ab051760b0d07c768575fa7d35bc41cc03
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — HTMLOListElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [`line-height` CSS property](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) · [`<ol>` HTML ordered list element](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlolistelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlolistelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLOListElement`

## Reference text

The **`HTMLOListElement`** interface provides special properties (beyond those defined on the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating ordered list elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLOListElement.reversed](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement/reversed)
  - : A boolean value reflecting the [`reversed`](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and defining if the numbering is descending, that is its value is `true`, or ascending (`false`).
- [HTMLOListElement.start](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement/start)
  - : A `long` value reflecting the [`start`](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and defining the value of the first number of the first element of the list.
- [HTMLOListElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement/type)
  - : A string value reflecting the [`type`](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and defining the kind of marker to be used to display. It can have the following values:
    - `'1'` meaning that decimal numbers are used: `1`, `2`, `3`, `4`, `5`, …
    - `'a'` meaning that the lowercase latin alphabet is used: `a`, `b`, `c`, `d`, `e`, …
    - `'A'` meaning that the uppercase latin alphabet is used: `A`, `B`, `C`, `D`, `E`, …
    - `'i'` meaning that the lowercase latin numerals are used: `i`, `ii`, `iii`, `iv`, `v`, …
    - `'I'` meaning that the uppercase latin numerals are used: `I`, `II`, `III`, `IV`, `V`, …

- [HTMLOListElement.compact](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement/compact) *[deprecated]*
  - : A boolean value indicating that spacing between list items should be reduced. This property reflects the [`compact`](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) attribute only, it doesn't consider the [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) CSS property used for that behavior in modern pages.

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOListElement)

## See also

- The HTML element implementing this interface: [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md).
