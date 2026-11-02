---
title: 'MDN — Document: getElementsByTagName() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10dc03c337d7b317969fa533a96d5f9cd7afbcdd309c74c765ea536d0bd8d211
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — Document: getElementsByTagName() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [Document: getElementsByTagNameNS() method](Web-API-Document-getElementsByTagNameNS--3c0008212c.md) · [Document: querySelector() method](Web-API-Document-querySelector--9e4e04059a.md) · [Element: getElementsByTagName() method](Web-API-Element-getElementsByTagName--0b6b9cb013.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementsbytagname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementsbytagname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.getElementsByTagName`

## Reference text

The **`getElementsByTagName`** method of
[Document](Web-API-Document--50ea3a2869.md) interface returns an
[HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of elements with the given tag name.

The complete
document is searched, including the root node. The returned `HTMLCollection`
is live, meaning that it updates itself automatically to stay in sync with the DOM tree
without having to call `document.getElementsByTagName()` again.

## Syntax

```js-nolint
getElementsByTagName(name)
```

### Parameters

- `name`
  - : A string representing the name of the elements. The special
    string `*` represents all elements.

### Return value

A live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of found elements in the order they appear in the tree.

## Examples

In the following example, `getElementsByTagName()` starts from a particular
parent element and searches top-down recursively through the DOM from that parent
element, building a collection of all descendant elements which match the tag
`name` parameter. This demonstrates both
`document.getElementsByTagName()` and the functionally identical
[Element.getElementsByTagName()](Web-API-Element-getElementsByTagName--0b6b9cb013.md), which starts the search at a specific
element within the DOM tree.

Clicking the buttons uses `getElementsByTagName()` to count the descendant
paragraph elements of a particular parent (either the document itself or one of two
nested [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements).

```html
<p>Some outer text</p>
<p>Some outer text</p>

<div id="div1">
  <p>Some div1 text</p>
  <p>Some div1 text</p>
  <p>Some div1 text</p>

  <div id="div2">
    <p>Some div2 text</p>
    <p>Some div2 text</p>
  </div>
</div>

<p>Some outer text</p>
<p>Some outer text</p>

<button id="btn1">Show all p elements in document</button>
<br />
<button id="btn2">Show all p elements in div1 element</button>
<br />
<button id="btn3">Show all p elements in div2 element</button>
```

```css
body {
  border: solid green 3px;
}

#div1 {
  border: solid blue 3px;
}

#div2 {
  border: solid red 3px;
}
```

```js
function getAllParaElems() {
  const allParas = document.getElementsByTagName("p");
  const num = allParas.length;
  alert(`There are ${num} paragraph in this document`);
}

function div1ParaElems() {
  const div1 = document.getElementById("div1");
  const div1Paras = div1.getElementsByTagName("p");
  const num = div1Paras.length;
  alert(`There are ${num} paragraph in #div1`);
}

function div2ParaElems() {
  const div2 = document.getElementById("div2");
  const div2Paras = div2.getElementsByTagName("p");
  const num = div2Paras.length;
  alert(`There are ${num} paragraph in #div2`);
}

document.getElementById("btn1").addEventListener("click", getAllParaElems);
document.getElementById("btn2").addEventListener("click", div1ParaElems);
document.getElementById("btn3").addEventListener("click", div2ParaElems);
```

## Notes

When called on an HTML document, `getElementsByTagName()` lower-cases its
argument before proceeding. This is undesirable when trying to match [camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) SVG
elements in a subtree in an HTML document.
[document.getElementsByTagNameNS()](Web-API-Document-getElementsByTagNameNS--3c0008212c.md) is useful in that case. See also
[Firefox bug 499656](https://bugzil.la/499656).

`document.getElementsByTagName()` is similar to
[Element.getElementsByTagName()](Web-API-Element-getElementsByTagName--0b6b9cb013.md), except that its search encompasses the
whole document.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagName)

## See also

- [Element.getElementsByTagName()](Web-API-Element-getElementsByTagName--0b6b9cb013.md)
- [document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md) to return a reference to an element by its
  `id`
- [document.getElementsByName()](https://developer.mozilla.org/en-US/docs/Web/API/document/getElementsByName) to return a reference to an element by
  its `name`
- [document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) for powerful selectors via queries like
  `'div.myclass'`
