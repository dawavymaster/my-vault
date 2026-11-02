---
title: 'MDN — Document: getElementsByClassName() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByClassName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e4f73ccedbf3b8c149a858cbc7288c860861ed71b669db0df43e0a2492a9a8fc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — Document: getElementsByClassName() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element: getElementsByClassName() method](Web-API-Element-getElementsByClassName--e9c2e547a7.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByClassName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementsbyclassname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getelementsbyclassname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.getElementsByClassName`

## Reference text

The **`getElementsByClassName`** method of
[Document](Web-API-Document--50ea3a2869.md) interface returns an array-like object
of all child elements which have all of the given class name(s).

When called on
the [document](Web-API-Document--50ea3a2869.md) object, the complete document is searched, including the
root node. You may also call [getElementsByClassName()](Web-API-Element-getElementsByClassName--e9c2e547a7.md) on any element; it will return only elements which are descendants of the specified root element with the given class name(s).

> [!WARNING]
> This is a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md). Changes in the DOM will
> reflect in the array as the changes occur. If an element selected by this array no
> longer qualifies for the selector, it will automatically be removed. Be aware of this
> for iteration purposes.

## Syntax

```js-nolint
getElementsByClassName(names)
```

### Parameters

- `names`
  - : A string representing the class name(s) to match; multiple class names are separated by whitespace.

### Return value

A live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of found elements.

## Examples

Get all elements that have a class of 'test':

```js
document.getElementsByClassName("test");
```

Get all elements that have both the 'red' and 'test' classes:

```js
document.getElementsByClassName("red test");
```

Get all elements that have a class of 'test', inside of an element that has the ID of
'main':

```js
document.getElementById("main").getElementsByClassName("test");
```

Get the first element with a class of 'test', or `undefined` if there is no
matching element:

```js
document.getElementsByClassName("test")[0];
```

We can also use methods of Array.prototype on any [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) by
passing the `HTMLCollection` as the method's _this_ value. Here
we'll find all div elements that have a class of 'test':

```js
const testElements = document.getElementsByClassName("test");
const testDivs = Array.prototype.filter.call(
  testElements,
  (testElement) => testElement.nodeName === "DIV",
);
```

### Get the first element whose class is 'test'

This is the most commonly used method of operation.

```html
<div id="parent-id">
  <p>hello world 1</p>
  <p class="test">hello world 2</p>
  <p>hello world 3</p>
  <p>hello world 4</p>
</div>
```

```js
const parentDOM = document.getElementById("parent-id");

const test = parentDOM.getElementsByClassName("test"); // a list of matching elements, *not* the element itself
console.log(test); // HTMLCollection[1]

const testTarget = parentDOM.getElementsByClassName("test")[0]; // the first element, as we wanted
console.log(testTarget); // <p class="test">hello world 2</p>
```

### Multiple Classes Example

`document.getElementsByClassName` works very similarly to
`document.querySelector` and `document.querySelectorAll`. Only
elements with ALL of the classNames specified are selected.

#### HTML

```html
<span class="orange fruit">Orange Fruit</span>
<span class="orange juice">Orange Juice</span>
<span class="apple juice">Apple Juice</span>
<span class="foo bar">Something Random</span>
<textarea id="resultArea"></textarea>
```

```css hidden
#resultArea {
  width: 98%;
  height: 7em;
}
```

#### JavaScript

```js
// getElementsByClassName only selects elements that have both given classes
const allOrangeJuiceByClass = document.getElementsByClassName("orange juice");
let result = "document.getElementsByClassName('orange juice')";
for (const el of allOrangeJuiceByClass) {
  result += `\n  ${el.textContent}`;
}

// querySelector only selects full complete matches
const allOrangeJuiceQuery = document.querySelectorAll(".orange.juice");
result += "\n\ndocument.querySelectorAll('.orange.juice')";
for (const el of allOrangeJuiceQuery) {
  result += `\n  ${el.textContent}`;
}

document.getElementById("resultArea").value = result;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByClassName)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByClassName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementsByClassName)
