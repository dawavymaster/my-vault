---
title: MDN — SVGElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd34b577842f6695f12de4c4ec342363511a4762a9b578426bb5a021c1f91174
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 383
---

# MDN — SVGElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [Element](Web-API-Element--269bf6482f.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement: dataset property](Web-API-HTMLElement-dataset--6e32cb62fe.md) · [SVGElement: focus() method](Web-API-SVGElement-focus--0eb8577aa6.md) · [SVGElement: nonce property](Web-API-SVGElement-nonce--b0fb3dbb3b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGElement`

## Reference text

All of the SVG DOM interfaces that correspond directly to elements in the SVG language derive from the `SVGElement` interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement)

## Instance properties

_Also inherits properties from the [Element](Web-API-Element--269bf6482f.md) interface._

- [SVGElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/attributeStyleMap) *[read-only]*
  - : A [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap) representing the declarations of the element's [style](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/style) attribute.
- [SVGElement.autofocus](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/autofocus)
  - : Whether the control should be focused when the page loads, or when a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) or [popover](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) become shown.
- [SVGElement.className](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/className) *[deprecated]* *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) that reflects the value of the [class](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/class) attribute on the given element, or the empty string if `class` is not present. This attribute is deprecated and may be removed in a future version of this specification. Authors are advised to use [Element.classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList) instead.
- [SVGElement.dataset](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/dataset) *[read-only]*
  - : A [DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap) object which provides a list of key/value pairs of named data attributes which correspond to [custom data attributes](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md) attached to the element. These can also be defined in SVG using attributes of the form [data-*](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/data-*), where `*` is the key name for the pair. This works just like HTML's [HTMLElement.dataset](Web-API-HTMLElement-dataset--6e32cb62fe.md) property and HTML's [`data-*`](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) global attribute.
- [SVGElement.nonce](Web-API-SVGElement-nonce--b0fb3dbb3b.md)
  - : Returns the cryptographic number used once that is used by Content Security Policy to determine whether a given fetch will be allowed to proceed.
- [SVGElement.ownerSVGElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/ownerSVGElement) *[read-only]*
  - : An [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md) referring to the nearest ancestor [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element. `null` if the given element is the outermost `<svg>` element.
- [SVGElement.style](Web-API-SVGElement-style--22a561b6a9.md)
  - : A [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) representing the declarations of the element's [style](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/style) attribute.
- [SVGElement.tabIndex](Web-API-SVGElement-tabIndex--291bd6c681.md)
  - : The position of the element in the tabbing order.
- [SVGElement.viewportElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/viewportElement) *[read-only]*
  - : The `SVGElement` which established the current viewport. Often the nearest ancestor [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element. `null` if the given element is the outermost `<svg>` element.

## Instance methods

_This interface also inherits methods from [Element](Web-API-Element--269bf6482f.md)._

- [SVGElement.blur()](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/blur)
  - : Removes keyboard focus from the currently focused element.
- [SVGElement.focus()](Web-API-SVGElement-focus--0eb8577aa6.md)
  - : Makes the element the current keyboard focus.

## Events

Listen to these events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the equivalent `on...` handler property.

- [`error`](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/error_event)
  - : Fired when an SVG element does not load properly or when an error occurs during script execution.
- [`load`](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/load_event)
  - : Fires on an `SVGElement` when it is loaded in the browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement)

## See also

- HTML [`data-*`](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) attribute
- SVG [data-*](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/data-*) attribute
- [Using custom data attributes in HTML](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md)
