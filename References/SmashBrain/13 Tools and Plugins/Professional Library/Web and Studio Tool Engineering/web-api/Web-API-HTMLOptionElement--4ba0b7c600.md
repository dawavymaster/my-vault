---
title: MDN — HTMLOptionElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3ce39df83c8d216218bd8e8f7e2731358db052e22f244c751a4df7f5fc99f923
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 314
---

# MDN — HTMLOptionElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLOptionElement: Option() constructor](Web-API-HTMLOptionElement-Option--d2d1810c63.md) · [HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloptionelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloptionelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLOptionElement`

## Reference text

The **`HTMLOptionElement`** interface represents [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements and inherits all properties and methods of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement)

## Constructor

- [Option()](Web-API-HTMLOptionElement-Option--d2d1810c63.md)
  - : Returns a newly created `HTMLOptionElement` object. It has four parameters: the text to display, `text`, the value associated, `value`, the value of `defaultSelected`, and the value of `selected`. The last three parameters are optional.

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLOptionElement.defaultSelected](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/defaultSelected)
  - : Has a value of either `true` or `false` that shows the initial value of the [`selected`](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) HTML attribute, indicating whether the option is selected by default or not.
- [HTMLOptionElement.disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/disabled)
  - : Has a value of either `true` or `false` representing the value of the [`disabled`](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) HTML attribute, which indicates that the option is unavailable to be selected.
- [HTMLOptionElement.form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/form) *[read-only]*
  - : A [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) representing the same value as the `form` of the corresponding [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element, if the option is a descendant of a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element, or null if none is found.
- [HTMLOptionElement.index](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/index) *[read-only]*
  - : A `long` representing the position of the option within the list of options it belongs to, in tree-order. If the option is not part of a list of options, like when it is part of the [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element, the value is `0`.
- [HTMLOptionElement.label](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/label)
  - : A string that reflects the value of the [`label`](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) HTML attribute, which provides a label for the option. If this attribute isn't specifically set, reading it returns the element's [text](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/text) content.
- [HTMLOptionElement.selected](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/selected)
  - : Has a value of either `true` or `false` that indicates whether the option is currently selected.
- [HTMLOptionElement.text](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/text)
  - : A string that contains the text content of the element.
- [HTMLOptionElement.value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/value)
  - : A string that reflects the value of the [`value`](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) HTML attribute, if it exists; otherwise reflects value of the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) property.

## Instance methods

_Doesn't implement any specific method, but inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement)

## See also

- [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md)
- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)
- [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md)
- [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md)
- [HTMLOptionsCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection)
- [HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md)
- [HTMLOptGroupElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptGroupElement)
- [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)
- [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md)
