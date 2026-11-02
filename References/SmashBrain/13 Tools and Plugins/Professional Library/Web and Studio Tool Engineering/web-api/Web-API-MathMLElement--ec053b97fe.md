---
title: MDN — MathMLElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b59182a19604d01f166c73000f93c7d51711a4f371dd9ea5ff20a2dbb4777e08
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — MathMLElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [MathMLElement: focus() method](Web-API-MathMLElement-focus--849ebad82e.md) · [MathMLElement: style property](Web-API-MathMLElement-style--a7861ad903.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MathMLElement`

## Reference text

The **`MathMLElement`** interface represents any [MathML](../web-mathml/Web-MathML--414559e9bd.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement)

## Instance properties

_Also inherits properties from its parent, [Element](Web-API-Element--269bf6482f.md)_.

- [MathMLElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/attributeStyleMap) *[read-only]*
  - : A [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap) representing the declarations of the element's `style` attribute.
- [MathMLElement.autofocus](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/autofocus)
  - : Whether the control should be focused when the page loads, or when a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) or [popover](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) become shown.
- [MathMLElement.dataset](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/dataset) *[read-only]*
  - : A [DOMStringMap](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringMap) object which provides a list of key/value pairs of named data attributes which correspond to [custom data attributes](../web-html/Web-HTML-How_to-Use_data_attributes--03342fb2f0.md) attached to the element. These correspond to MathML's [`data-*`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/data-*) global attributes.
- [MathMLElement.nonce](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/nonce)
  - : Returns the cryptographic number used once that is used by Content Security Policy to determine whether a given fetch will be allowed to proceed.
- [MathMLElement.style](Web-API-MathMLElement-style--a7861ad903.md)
  - : A [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) representing the declarations of the element's `style` attribute.
- [MathMLElement.tabIndex](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/tabIndex)
  - : The position of the element in the tabbing order.

## Instance methods

_This interface also inherits methods from its parent, [Element](Web-API-Element--269bf6482f.md)_.

- [MathMLElement.blur()](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/blur)
  - : Removes keyboard focus from the currently focused element.
- [MathMLElement.focus()](Web-API-MathMLElement-focus--849ebad82e.md)
  - : Makes the element the current keyboard focus.

## Examples

### MathML

```html
<math>
  <msqrt>
    <mi>x</mi>
  </msqrt>
</math>
```

### JavaScript

```js
document.querySelector("msqrt").constructor.name; // MathMLElement
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement)

## See also

- [Element](Web-API-Element--269bf6482f.md)
- [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)
- [SVGElement](Web-API-SVGElement--3f498e5b8b.md)
