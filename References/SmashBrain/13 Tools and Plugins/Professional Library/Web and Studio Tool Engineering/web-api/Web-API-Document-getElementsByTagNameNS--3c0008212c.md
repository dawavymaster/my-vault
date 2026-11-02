---
title: 'MDN — Document: getElementsByTagNameNS() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagNameNS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: abde558752429cc94561c33efb9e3313b523e409f63909d8f8385f29adcac79d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — Document: getElementsByTagNameNS() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: getElementsByTagName() method](Web-API-Document-getElementsByTagName--1bbc914679.md) · [Element: namespaceURI property](Web-API-Element-namespaceURI--f5974ad9cb.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagNameNS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementsbytagnamens/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementsbytagnamens/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.getElementsByTagNameNS`

## Reference text

Returns a list of elements with the given tag name belonging to the given namespace.
The complete document is searched, including the root node.

## Syntax

```js-nolint
getElementsByTagNameNS(namespace, name)
```

### Parameters

- `namespace`
  - : The namespace URI of elements to look for (see [element.namespaceURI](Web-API-Element-namespaceURI--f5974ad9cb.md)).
- `name`
  - : Either the local name of elements to look for or the special value `*`, which matches all elements (see [element.localName](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName)).

    > [!NOTE]
    > Unlike [document.getElementsByTagName()](Web-API-Document-getElementsByTagName--1bbc914679.md), the parameters for `getElementsByTagNameNS()` are case-sensitive.

### Return value

A live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of found elements in the order they appear in the tree.

## Examples

In the following example `getElementsByTagNameNS` starts from a particular
parent element, and searches top-down recursively through the DOM from that parent
element, looking for child elements matching the tag `name` parameter.

Note that when the node on which `getElementsByTagName` is invoked is not
the `document` node, in fact the
[element.getElementsByTagNameNS](https://developer.mozilla.org/en-US/docs/Web/API/element/getElementsByTagNameNS) method is used.

To use the following example, just copy/paste it into a new file saved with the .xhtml
extension.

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
  const allParas = document.getElementsByTagNameNS(
    "http://www.w3.org/1999/xhtml",
    "p",
  );
  const num = allParas.length;
  alert(`There are ${num} &lt;p&gt; elements in this document`);
}

function div1ParaElems() {
  const div1 = document.getElementById("div1");
  const div1Paras = div1.getElementsByTagNameNS(
    "http://www.w3.org/1999/xhtml",
    "p",
  );
  const num = div1Paras.length;
  alert(`There are ${num} &lt;p&gt; elements in div1 element`);
}

function div2ParaElems() {
  const div2 = document.getElementById("div2");
  const div2Paras = div2.getElementsByTagNameNS(
    "http://www.w3.org/1999/xhtml",
    "p",
  );
  const num = div2Paras.length;
  alert(`There are ${num} &lt;p&gt; elements in div2 element`);
}

document.getElementById("btn1").addEventListener("click", getAllParaElems);
document.getElementById("btn2").addEventListener("click", div1ParaElems);
document.getElementById("btn3").addEventListener("click", div2ParaElems);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagNameNS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByTagNameNS)

## See also

- [Element.getElementsByTagNameNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagNameNS)
