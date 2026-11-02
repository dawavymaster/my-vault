---
title: MDN — HTMLMeterElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63f9c9eaae176ead86a40cd34913c779324c55eb109177b79506ccf3fc01bce0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — HTMLMeterElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [NodeList](Web-API-NodeList--2c2c092e66.md) · [`<label>` HTML label element](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) · [`<meter>` HTML meter element](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmeterelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmeterelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLMeterElement`

## Reference text

The HTML [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) elements expose the **`HTMLMeterElement`** interface, which provides special properties and methods (beyond the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) object interface they also have available to them by inheritance) for manipulating the layout and presentation of [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement)

## Instance properties

_Also inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLMeterElement.high](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement/high)
  - : A `double` representing the value of the high boundary, reflecting the [`high`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) attribute.
- [HTMLMeterElement.low](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement/low)
  - : A `double` representing the value of the low boundary, reflecting the [`low`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) attribute.
- [HTMLMeterElement.max](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement/max)
  - : A `double` representing the maximum value, reflecting the [`max`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) attribute.
- [HTMLMeterElement.min](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement/min)
  - : A `double` representing the minimum value, reflecting the [`min`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) attribute.
- [HTMLMeterElement.optimum](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement/optimum)
  - : A `double` representing the optimum, reflecting the [`optimum`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) attribute.
- [HTMLMeterElement.value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement/value)
  - : A `double` representing the current value, reflecting the [`value`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) attribute.
- [HTMLMeterElement.labels](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement/labels) *[read-only]*
  - : A [NodeList](Web-API-NodeList--2c2c092e66.md) of [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements that are associated with the element.

## Instance methods

_This interface does not implement any specific methods but inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMeterElement)

## See also

- The HTML element implementing this interface: [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md)
