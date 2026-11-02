---
title: MDN — HTMLStyleElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f292fc03b50581d09f8e30545036d574917e962a3dd921a42a52777a989f256c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — HTMLStyleElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLStyleElement: disabled property](Web-API-HTMLStyleElement-disabled--28fab0e0ce.md) · [`<style>` HTML style information element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlstyleelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlstyleelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLStyleElement`

## Reference text

The **`HTMLStyleElement`** interface represents a [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element. It inherits properties and methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).

In most cases, this interface doesn't allow you to manipulate the CSS it contains. To manipulate CSS, see [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md) for an overview of the objects used to manipulate specified CSS properties using the DOM.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLStyleElement.blocking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/blocking)
  - : A string indicating that certain operations should be blocked on the fetching of critical subresources. It reflects the `blocking` attribute of the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element.
- [HTMLStyleElement.media](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/media)
  - : A string reflecting the HTML attribute representing the intended destination medium for style information.
- [HTMLStyleElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/type) *[deprecated]*
  - : A string reflecting the HTML attribute representing the type of style being applied by this statement.
- [HTMLStyleElement.disabled](Web-API-HTMLStyleElement-disabled--28fab0e0ce.md)
  - : A boolean value indicating whether or not the associated stylesheet is disabled.
- [HTMLStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/sheet) *[read-only]*
  - : Returns the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) object associated with the given element, or `null` if there is none.

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement)

## See also

- The HTML element implementing this interface: [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md).
- [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md) to see how to manipulate CSS.
