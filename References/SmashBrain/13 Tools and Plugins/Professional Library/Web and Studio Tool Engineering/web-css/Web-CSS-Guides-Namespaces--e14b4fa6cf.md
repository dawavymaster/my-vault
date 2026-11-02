---
title: MDN — CSS namespaces
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Namespaces
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae26e4acc8e03ad5db72b661ea92f8bd74fe655d6186d1ab0d38cc289a1394f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — CSS namespaces

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createAttributeNS() method](../web-api/Web-API-Document-createAttributeNS--500329e515.md) · [Document: createElementNS() method](../web-api/Web-API-Document-createElementNS--231977e422.md) · [Document: getElementsByTagNameNS() method](../web-api/Web-API-Document-getElementsByTagNameNS--3c0008212c.md) · [Document: querySelectorAll() method](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) · [Element: getAttributeNS() method](../web-api/Web-API-Element-getAttributeNS--a7e44bd6f7.md) · [Element: getAttributeNodeNS() method](../web-api/Web-API-Element-getAttributeNodeNS--dd178cac50.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Namespaces) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/namespaces/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/namespaces/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-namespaces/`

## Reference text

The **CSS namespaces** module defines the syntax for using [namespaces](https://developer.mozilla.org/en-US/docs/Glossary/namespace) in CSS.

CSS isn't just for styling HTML. A stylesheet may be used to style SVG, MathML, XML, or HTML, each of which has a different namespace or a document containing multiple namespaces.

The [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) at-rule defined in this module enables distinguishing between same-named elements in different namespaces. Element tag names are not unique to a single language. For example, the `<a>` element isn't limited to HTML. You may want to style the `<a>`s within your SVGs differently from the links in your HTML. You also will likely want to ensure that [querySelectorAll(\"a\")](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) selects the right kind of element. Namespacing can help.

The `@namespace` rule is used for declaring a default namespace and for binding namespaces to namespace prefixes. The namespaces module also defines the syntax for using these prefixes to represent namespace-qualified names. That's it. What a name means or if the name is even valid depends on the context and host language.

## Reference

### At-rules and descriptors

- [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md)

## Guides

- [Namespaces crash course](../web-svg/Web-SVG-Guides-Namespaces_crash_course--d993acc4c7.md)
  - : Deep dive into what a namespace is and how they are used in XML and XML-based markup languages.

## Related concepts

- CSS [namespace separator (`|`)](Web-CSS-Reference-Selectors-Namespace_separator--b415ade90d.md) combinator
- CSS [type selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors)
- CSS [universal selector](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md)
- [CSSNamespaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSNamespaceRule) interface
  - [CSSNamespaceRule.namespaceURI](https://developer.mozilla.org/en-US/docs/Web/API/CSSNamespaceRule/namespaceURI) property
  - [CSSNamespaceRule.prefix](https://developer.mozilla.org/en-US/docs/Web/API/CSSNamespaceRule/prefix) property
- [`Document.createAttributeNS()`](../web-api/Web-API-Document-createAttributeNS--500329e515.md) method
- [`Document.createElementNS()`](../web-api/Web-API-Document-createElementNS--231977e422.md) method
- [`Document.getElementsByTagNameNS()`](../web-api/Web-API-Document-getElementsByTagNameNS--3c0008212c.md) method
- [`Element.getAttributeNodeNS()`](../web-api/Web-API-Element-getAttributeNodeNS--dd178cac50.md) method
- [`Element.getAttributeNS()`](../web-api/Web-API-Element-getAttributeNS--a7e44bd6f7.md) method
- [`Element.getElementsByTagNameNS()`](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagNameNS) method
- [`Element.hasAttributeNS()`](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttributeNS) method
- [`Element.namespaceURI`](../web-api/Web-API-Element-namespaceURI--f5974ad9cb.md) property
- [`Element.removeAttributeNS()`](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttributeNS) method
- [`Element.setAttributeNS()`](../web-api/Web-API-Element-setAttributeNS--e37f453f4a.md) method
- [`Element.setAttributeNodeNS()`](../web-api/Web-API-Element-setAttributeNodeNS--447d531156.md) method
- [`NamedNodeMap.getNamedItemNS()`](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/getNamedItemNS) method
- [`NamedNodeMap.removeNamedItemNS()`](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/removeNamedItemNS) method
- [`NamedNodeMap.setNamedItemNS()`](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/setNamedItemNS) method
- [Namespace](https://developer.mozilla.org/en-US/docs/Glossary/Namespace) glossary term

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Namespaces)

## See also

- [`<a>`](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) SVG element
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) data type
- [CSS at-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
- [CSS at-rule functions](Web-CSS-Reference-At-rules-At-rule_functions--d007570d32.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)
