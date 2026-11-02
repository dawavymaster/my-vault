---
title: 'MDN — Element: tagName property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/tagName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27f7e99a457dc26d37dd0ea306df90fdaa51733ff4fb121939eee27b60937174
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — Element: tagName property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Node](Web-API-Node--b814dc1657.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/tagName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/tagname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/tagname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.tagName`

## Reference text

The **`tagName`** read-only property
of the [Element](Web-API-Element--269bf6482f.md) interface returns the tag name of the element on which
it's called.

For example, if the element is an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), its
`tagName` property is `IMG` (for HTML documents; it may be cased
differently for XML/XHTML documents). Note: You can use the [localName](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName) property
to access the Element's local name — which for the case in the example is `img` (lowercase).

## Value

A string indicating the element's tag name. This string's capitalization depends on the
document type:

- For DOM trees which represent HTML documents, the returned tag name is always in the
  canonical upper-case form. For example, `tagName` called on a
  [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element returns `"DIV"`.
- The tag names of elements in an XML DOM tree are returned in the same case in which
  they're written in the original XML file. If an XML document includes a tag
  `"<SomeTag>"`, then the `tagName` property's value is
  `"SomeTag"`.

For [Element](Web-API-Element--269bf6482f.md) objects, the value of `tagName` is the same as
the value of the [nodeName](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeName) property the element object
inherits from [Node](Web-API-Node--b814dc1657.md).

## Examples

### HTML

```html
<span id="born">When I was born…</span>
```

### JavaScript

```js
const span = document.getElementById("born");
console.log(span.tagName);
```

In XHTML (or any other XML format), the original case will be maintained, so
`"span"` would be output in case the original tag name was created lowercase.
In HTML, `"SPAN"` would be output instead regardless of the case used while
creating the original document.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/tagName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/tagName)

## See also

- [Element.localName](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName)
