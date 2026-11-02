---
title: 'MDN — Element: className property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/className
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecb82cbc7c1c365c0c0ff5d47c661fd55214125d10def1a8e93cca9735b139e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — Element: className property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [Element: setAttribute() method](Web-API-Element-setAttribute--94bc409c95.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [`class` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/className) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/classname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/classname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.className`

## Reference text

The **`className`** property of the [Element](Web-API-Element--269bf6482f.md) interface reflects the element's [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) content attribute.

## Value

A string representing the class or space-separated classes of the current element.

## Examples

```js
const el = document.getElementById("item");
el.className = el.className === "active" ? "inactive" : "active";
```

## Notes

The name `className` is used for this property instead of `class`
because of conflicts with the "class" keyword in many languages which are used to
manipulate the DOM.

`className` can also be an instance of [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) if
the `element` is an [SVGElement](Web-API-SVGElement--3f498e5b8b.md). It is easier to get/set the
`class` attribute of an element using [Element.getAttribute](Web-API-Element-getAttribute--fb77ab1e84.md) and
[Element.setAttribute](Web-API-Element-setAttribute--94bc409c95.md) if you are dealing with SVG elements. However, take
into account that [Element.getAttribute](Web-API-Element-getAttribute--fb77ab1e84.md) returns
[`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)
instead of `""` if the `element` has an empty [`class` attribute](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md).

```js
elm.setAttribute("class", "my-class");
const myClass = elm.getAttribute("class");
```

> [!NOTE]
> `class` is the name of an **HTML Attribute**, while
> `className` is the name of a **DOM Property**.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/className)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/className)

## See also

- [element.classList](https://developer.mozilla.org/en-US/docs/Web/API/element/classList)
