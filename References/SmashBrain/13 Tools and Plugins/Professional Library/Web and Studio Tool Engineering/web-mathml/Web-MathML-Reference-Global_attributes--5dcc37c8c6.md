---
title: MDN — MathML global attributes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09070bcea660c7d61dde1f1f73b557babe5c94c2d0f4948637f8c2c1d4dd599f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 775
---

# MDN — MathML global attributes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Document: getElementsByClassName() method](../web-api/Web-API-Document-getElementsByClassName--cd9408fc37.md) · [DOM events](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [MathMLElement](../web-api/Web-API-MathMLElement--ec053b97fe.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/global_attributes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/global_attributes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `mathml.global_attributes`

## Reference text

**Global attributes** are attributes common to all MathML elements; they can be used on all elements, though they may have no effect on some elements.

Global attributes may be specified on all [MathML elements](Web-MathML-Reference-Element--5883207740.md), _even those not specified in the standard_. That means that any non-standard elements must still permit these attributes, even though using those elements means that the document is no longer MathML-compliant.

In addition to the basic MathML global attributes, the following global attributes also exist:

- The [event handler](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md) attributes such as **`onclick`**, **`onfocus`**, etc.
- The [`href`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/href) attribute for making MathML element a hyperlink.

## List of global attributes

- [`autofocus`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/autofocus)
  - : A boolean attribute that indicates that the element should be focused on page load.
- [`class`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/class)
  - : A space-separated list of the classes of the element. Classes allow CSS and JavaScript to select and access specific elements via the [class selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors) or functions like the method [Document.getElementsByClassName()](../web-api/Web-API-Document-getElementsByClassName--cd9408fc37.md).
- [`data-*`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/data-*)
  - : Forms a class of attributes, called custom data attributes, that allow proprietary information to be exchanged between the [MathML](Web-MathML--414559e9bd.md) and its [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) representation that may be used by scripts. All such custom data are available via the [MathMLElement](../web-api/Web-API-MathMLElement--ec053b97fe.md) interface of the element the attribute is set on. The [MathMLElement.dataset](https://developer.mozilla.org/en-US/docs/Web/API/MathMLElement/dataset) property gives access to them.
- [`dir`](Web-MathML-Reference-Global_attributes-dir--1abb0b3bf8.md)
  - : An [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicating the directionality of the MathML element. It can have the following values:
    - `ltr`, which means _left to right_ and is used to render mathematical expressions from the left to the right (e.g., English or Moroccan style);
    - `rtl`, which means _right to left_ and is used to render mathematical expressions from the right to the left (e.g., Maghreb or Machrek style);
- [`displaystyle`](Web-MathML-Reference-Global_attributes-displaystyle--0bc6fe3636.md):
  - : A boolean setting the [math-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/math-style) for the element.
    - `true`, which means `normal`.
    - `false`, which means `compact`.
- [`id`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/id)
  - : Defines a unique identifier (ID) which must be unique in the whole document. Its purpose is to identify the element when linking (using a fragment identifier), scripting, or styling (with CSS).
- [`mathbackground`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/mathbackground)
  - : A [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) for the element.
- [`mathcolor`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/mathcolor)
  - : A [color](../web-css/Web-CSS-Reference-Properties-color--f108db4a3a.md) for the element.
- [`mathsize`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/mathsize)
  - : A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) used as a [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) for the element.
- [`nonce`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/nonce)
  - : A cryptographic [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) ("number used once") which can be used by [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) to determine whether a given fetch will be allowed to proceed.
- [`scriptlevel`](Web-MathML-Reference-Global_attributes-scriptlevel--83a502a6b5.md)
  - : Specifies a [math-depth](../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md) for the element. See the [scriptlevel page](Web-MathML-Reference-Global_attributes-scriptlevel--83a502a6b5.md) for accepted values and mapping.
- [`style`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/style)
  - : Contains [CSS](../web-css/Web-CSS--2f6ea8623d.md) styling declarations to be applied to the element. Note that it is recommended for styles to be defined in a separate file or files. This attribute and the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element have mainly the purpose of allowing for quick styling, for example for testing purposes.
- [`tabindex`](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes/tabindex)
  - : An integer attribute indicating if the element can take input focus (is _focusable_), if it should participate to sequential keyboard navigation, and if so, at what position. It can take several values:
    - a _negative value_ means that the element should be focusable, but should not be reachable via sequential keyboard navigation;
    - `0` means that the element should be focusable and reachable via sequential keyboard navigation, but its relative order is defined by the platform convention;
    - a _positive value_ means that the element should be focusable and reachable via sequential keyboard navigation; the order in which the elements are focused is the increasing value of the `tabindex`. If several elements share the same tabindex, their relative order follows their relative positions in the document.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Global_attributes)

## See also

- [Element](../web-api/Web-API-Element--269bf6482f.md) interface that allows querying most global attributes.
