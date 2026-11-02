---
title: MDN — CSSPseudoElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc85925d1466ee17edaaeaf5b8e4ab11bb9d64748cee1740df94ac63b517ec4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 296
upstream_status:
- experimental
---

# MDN — CSSPseudoElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSPseudoElement: parent property](Web-API-CSSPseudoElement-parent--9bad076ae4.md) · [CSSPseudoElement: pseudo() method](Web-API-CSSPseudoElement-pseudo--0e02997014.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: animate() method](Web-API-Element-animate--327b01fe89.md) · [Element: pseudo() method](Web-API-Element-pseudo--a2a59ffdc7.md) · [CSS pseudo-elements](../web-css/Web-CSS-Guides-Pseudo-elements--65c0340b34.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspseudoelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspseudoelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSPseudoElement`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement)

The **`CSSPseudoElement`** interface represents a [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md).

Instances of this interface may be obtained by calling [Element.pseudo()](Web-API-Element-pseudo--a2a59ffdc7.md) or [CSSPseudoElement.pseudo()](Web-API-CSSPseudoElement-pseudo--0e02997014.md).

## Instance properties

- [CSSPseudoElement.element](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/element) *[experimental]* *[read-only]*
  - : Returns the ultimate originating [Element](Web-API-Element--269bf6482f.md) of the pseudo-element.
- [CSSPseudoElement.parent](Web-API-CSSPseudoElement-parent--9bad076ae4.md) *[experimental]* *[read-only]*
  - : Returns the immediate originating element of the pseudo-element.
- [CSSPseudoElement.type](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/type) *[experimental]* *[read-only]*
  - : Returns the pseudo-element selector as a string.

## Instance methods

- [CSSPseudoElement.pseudo()](Web-API-CSSPseudoElement-pseudo--0e02997014.md) *[experimental]*
  - : Returns a `CSSPseudoElement` instance representing a specific [nested pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)

## Description

The **`CSSPseudoElement`** interface represents a [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md). You can retrieve a representation of a pseudo-element attached to a DOM element using the [Element.pseudo()](Web-API-Element-pseudo--a2a59ffdc7.md) method, or a representation of a [nested pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) (for example, the `::marker` in `::before::marker`) using the [CSSPseudoElement.pseudo()](Web-API-CSSPseudoElement-pseudo--0e02997014.md) method.

The [CSSPseudoElement.type](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/type) property returns a string representing the type of the pseudo-element. Supported types are:

- [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md)
- [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md)
- [::marker](../web-css/Web-CSS-Reference-Selectors--marker--63e857b3fa.md)

The [CSSPseudoElement.element](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/element) and [CSSPseudoElement.parent](Web-API-CSSPseudoElement-parent--9bad076ae4.md) properties sound similar, but they have a difference in functionality:

- The `element` property always returns an [Element](Web-API-Element--269bf6482f.md): A reference to the ultimate originating element of the pseudo-element or nested pseudo-element.
- The `parent` property returns a reference to the pseudo-element's _immediate_ originating element: This can be either an [Element](Web-API-Element--269bf6482f.md), or a `CSSPseudoElement` in the case of a [nested pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md).

## Examples

### Basic example using Element.pseudo

Using pseudo-elements, most modern browsers will automatically add quotation marks around text inside a [q](../web-html/Web-HTML-Reference-Elements-q--7e021ee412.md) element. (A style rule may be needed to add quotation marks in older browsers.) The example below demonstrates the basic properties of the `CSSPseudoElement` object representing the opening quotation mark.

```js
const element = document.querySelector("q");
const cssPseudoElement = element.pseudo("::before");
console.log(cssPseudoElement.element); // Outputs [object HTMLQuoteElement]
console.log(cssPseudoElement.type); // Outputs '::before'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement)

## See also

- [Element.pseudo()](Web-API-Element-pseudo--a2a59ffdc7.md)
- [Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Animations%20API)
- [Element.animate()](Web-API-Element-animate--327b01fe89.md)
- [CSS pseudo-elements](../web-css/Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
