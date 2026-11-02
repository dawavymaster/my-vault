---
title: MDN — SVGLengthList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49cfc3a09608c76ac2e26ef3f0906c4a59b523a6c21f33e5833cce6dd65372c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
---

# MDN — SVGLengthList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGAnimatedLengthList: animVal property](Web-API-SVGAnimatedLengthList-animVal--5503757e82.md) · [SVGAnimatedLengthList: baseVal property](Web-API-SVGAnimatedLengthList-baseVal--35a48a9738.md) · [SVGLength](Web-API-SVGLength--2a10c9d440.md) · [SVGLengthList: insertItemBefore() method](Web-API-SVGLengthList-insertItemBefore--4bdb21ff29.md) · [SVGLengthList: replaceItem() method](Web-API-SVGLengthList-replaceItem--6fcde176c9.md) · [SVGNumberList](Web-API-SVGNumberList--df5ee9f8fc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglengthlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglengthlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGLengthList`

## Reference text

The **`SVGLengthList`** interface defines a list of [SVGLength](Web-API-SVGLength--2a10c9d440.md) objects. It is used for the [baseVal](Web-API-SVGAnimatedLengthList-baseVal--35a48a9738.md) and [animVal](Web-API-SVGAnimatedLengthList-animVal--5503757e82.md) properties of [SVGAnimatedLengthList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList).

An `SVGLengthList` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

An `SVGLengthList` object is indexable and can be accessed like an array using [bracket notation](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md). Reading an index is equivalent to calling [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/getItem). Assigning to an index is equivalent to calling [replaceItem()](Web-API-SVGLengthList-replaceItem--6fcde176c9.md), including the exceptions it throws.

## Instance properties

- [length](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/length) *[read-only]*
  - : The number of items in the list.
- [numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/numberOfItems) *[read-only]*
  - : The number of items in the list.

## Instance methods

- [appendItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/appendItem)
  - : Inserts a new item at the end of the list.
- [clear()](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/clear)
  - : Clears all existing items from the list, with the result being an empty list.
- [initialize()](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/initialize)
  - : Clears all existing items from the list and re-initializes the list to hold the single item specified by the parameter.
- [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/getItem)
  - : Returns the specified item from the list.
- [insertItemBefore()](Web-API-SVGLengthList-insertItemBefore--4bdb21ff29.md)
  - : Inserts a new item into the list at the specified position.
- [removeItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/removeItem)
  - : Removes an existing item from the list.
- [replaceItem()](Web-API-SVGLengthList-replaceItem--6fcde176c9.md)
  - : Replaces an existing item in the list with a new item.

## Examples

### Using SVGLengthList

An `SVGLengthList` object can be retrieved from an [SVGAnimatedLengthList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList) object, which itself is retrievable from many animatable length attributes, such as [SVGTextPositioningElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPositioningElement/x).

#### HTML

```html
<svg
  viewBox="0 0 200 100"
  xmlns="http://www.w3.org/2000/svg"
  width="200"
  height="100">
  <text id="text1" x="10" y="50">Hello</text>
</svg>
<button id="equally-distribute">Equally distribute letters</button>
<button id="reset-spacing">Reset spacing</button>
<div>
  <b>Current <code>SVGLengthList</code></b>
  <pre><output id="output"></output></pre>
</div>
```

#### JavaScript

```js
const text = document.getElementById("text1");
const output = document.getElementById("output");
const list = text.x.baseVal;
function equallyDistribute() {
  list.clear();
  for (let i = 0; i < text.textContent.length; i++) {
    const length = text.ownerSVGElement.createSVGLength();
    length.value = i * 20 + 10;
    list.appendItem(length);
  }
  printList();
}
function resetSpacing() {
  const length = text.ownerSVGElement.createSVGLength();
  length.value = 10;
  list.initialize(length);
  printList();
}
function printList() {
  output.textContent = "";
  for (let i = 0; i < list.length; i++) {
    output.innerText += `${list.getItem(i).value}\n`;
  }
}
printList();

document
  .getElementById("equally-distribute")
  .addEventListener("click", equallyDistribute);
document
  .getElementById("reset-spacing")
  .addEventListener("click", resetSpacing);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList)

## See also

- [SVGNumberList](Web-API-SVGNumberList--df5ee9f8fc.md)
- [SVGPointList](Web-API-SVGPointList--3c66578507.md)
- [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md)
- [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md)
