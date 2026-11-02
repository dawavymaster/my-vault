---
title: MDN — `id` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/id
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2ff0065d91170320de2cab1fe643738b997887d39239624af63b3a0183a573d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — `id` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [Document: getElementById() method](../web-api/Web-API-Document-getElementById--c9318a2dca.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [ID selectors](../web-css/Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md) · [`<ident>` CSS type](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/id) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/id/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/id/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.id`

## Reference text

The **`id`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) defines an identifier (ID) that must be unique within the entire document.

[MDN InteractiveExample — HTML Demo: id](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/id)

```html interactive-example
<p>A normal, boring paragraph. Try not to fall asleep.</p>

<p id="exciting">The most exciting paragraph on the page. One of a kind!</p>
```

```css interactive-example
#exciting {
  background: linear-gradient(to bottom, #ffe8d4, #f69d3c);
  border: 1px solid dimgrey;
  padding: 10px;
  border-radius: 10px;
  box-shadow: 2px 2px 1px black;
}

#exciting::before {
  content: "ℹ️";
  margin-right: 5px;
}
```

## Syntax

An ID attribute's value must not contain [ASCII whitespace](https://developer.mozilla.org/en-US/docs/Glossary/Whitespace#in_html) characters. Browsers treat non-conforming IDs that contain whitespace as if the whitespace is part of the ID. In contrast to the [`class`](Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) attribute, which allows space-separated values, elements can only have one single ID value.

Technically, the value for an ID attribute may contain any other Unicode character. However, when used in CSS selectors, either from JavaScript using APIs like [Document.querySelector()](../web-api/Web-API-Document-querySelector--9e4e04059a.md) or in CSS stylesheets, ID attribute values must be valid [CSS identifiers](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md). This means that if an ID attribute value is not a valid CSS identifier (for example, `my?id` or `1234`) then it must be escaped before being used in a selector, either using the [CSS.escape()](https://developer.mozilla.org/en-US/docs/Web/API/CSS/escape_static) method or [manually](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md).

For this reason, it's recommended that developers choose values for ID attributes that are valid CSS identifiers that don't require escaping.

Also, not all valid ID attribute values are valid JavaScript identifiers. For example, `1234` is a valid attribute value but not a valid JavaScript identifier. This means that the value is not a valid variable name, so you can't access the element using code like `window.1234`. However, you can access it using `window["1234"]`.

## Description

The purpose of the ID attribute is to identify a single element when linking (using a [fragment identifier](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md)), scripting, or styling (with [CSS](../glossary/Glossary-CSS--1deefa136a.md)).

You can access elements with ID attributes as global properties of the `window` object, where the property name is the ID value, and the property value is the corresponding element. For example, given this markup:

```html
<p id="preamble"></p>
```

You can access this paragraph element in JavaScript using the following code:

```js
const content = window.preamble.textContent;
```

> [!WARNING]
> Relying on the `window["id-value"]` or `window.idValue` pattern is dangerous and discouraged because it can lead to unexpected conflicts with existing or future APIs in the browser.
> For example, if a browser introduces a built-in global property named `preamble` in the future, your code may no longer be able to access the HTML element.
> To avoid such conflicts, always use the [Document.getElementById()](../web-api/Web-API-Document-getElementById--c9318a2dca.md) or [Document.querySelector()](../web-api/Web-API-Document-querySelector--9e4e04059a.md) method to access elements by ID.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/id)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/id)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- [Element.id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id) that reflects this attribute.
- The [Document.getElementById](../web-api/Web-API-Document-getElementById--c9318a2dca.md) method.
- CSS [ID selectors](../web-css/Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md).
