---
title: MDN — NodeList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NodeList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 186412e5e791209e72e09a9a3b826a2849784d1d1776b13136bc080df22bec5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 528
---

# MDN — NodeList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: querySelectorAll() method](Web-API-Document-querySelectorAll--02146c012d.md) · [Element](Web-API-Element--269bf6482f.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: childNodes property](Web-API-Node-childNodes--569be46329.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.from()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NodeList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/nodelist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/nodelist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NodeList`

## Reference text

**`NodeList`** objects are collections of [nodes](Web-API-Node--b814dc1657.md), usually returned by properties such as [Node.childNodes](Web-API-Node-childNodes--569be46329.md) and methods such as [document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md).

This interface was an [attempt to create an unmodifiable list](https://stackoverflow.com/questions/74630989/why-use-domstringlist-rather-than-an-array/74641156#74641156) and only continues to be supported to not break code that's already using it. Modern APIs represent list structures using types based on JavaScript [arrays](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), thus making many array methods available, and at the same time imposing additional semantics on their usage (such as making their items read-only).

These historical reasons do not mean that you as a developer should avoid `NodeList`. You don't create `NodeList` objects yourself, but you get them from APIs such as [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md), and these APIs are not deprecated. However, be careful of the semantic differences from a real array.

Although `NodeList` is not an `Array`, it is possible to iterate over it with `forEach()`. It can also be converted to a real `Array` using [Array.from()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md).

## Live vs. Static NodeLists

Although they are both considered `NodeList` objects, there are 2 varieties of NodeList: _live_ and _static_.

In most cases, the `NodeList` is _live_, which means that changes in the DOM automatically update the collection.

For example, [Node.childNodes](Web-API-Node-childNodes--569be46329.md) is live:

```js
const parent = document.getElementById("parent");
let childNodes = parent.childNodes;
console.log(childNodes.length); // let's assume "2"
parent.appendChild(document.createElement("div"));
console.log(childNodes.length); // outputs "3"
```

In other cases, the `NodeList` is _static,_ where any changes in the DOM do not affect the content of the collection. The ubiquitous [document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md) method is the only API that returns a _static_ `NodeList`.

It's good to keep this distinction in mind when you choose how to iterate over the items in the `NodeList`, and whether you should cache the list's `length`.

## Instance properties

- [NodeList.length](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/length) *[read-only]*
  - : The number of nodes in the `NodeList`.

## Instance methods

- [NodeList.item()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/item)
  - : Returns an item in the list by its index, or `null` if the index is out-of-bounds.

    An alternative to accessing `nodeList[i]` (which instead returns `undefined` when `i` is out-of-bounds). This is mostly useful for non-JavaScript DOM implementations.

- [NodeList.entries()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/entries)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), allowing code to go through all key/value pairs contained in the collection. (In this case, the keys are integers starting from `0` and the values are nodes.)
- [NodeList.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/forEach)
  - : Executes a provided function once per `NodeList` element, passing the element as an argument to the function.
- [NodeList.keys()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/keys)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), allowing code to go through all the keys of the key/value pairs contained in the collection. (In this case, the keys are integers starting from `0`.)
- [NodeList.values()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/values)
  - : Returns an [iterator](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) allowing code to go through all values (nodes) of the key/value pairs contained in the collection.

## Example

It's possible to loop over the items in a `NodeList` using a [for](../web-javascript/Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop:

```js
for (let i = 0; i < myNodeList.length; i++) {
  let item = myNodeList[i];
}
```

**Don't use [`for...in`](../web-javascript/Web-JavaScript-Reference-Statements-for-in--2224c69633.md) to enumerate the items in `NodeList`s**, since they will _also_ enumerate its `length` and `item` properties and cause errors if your script assumes it only has to deal with [element](Web-API-Element--269bf6482f.md) objects. Also, `for...in` is not guaranteed to visit the properties in any particular order.

[`for...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loops over `NodeList` objects correctly:

```js
const list = document.querySelectorAll("input[type=checkbox]");
for (const checkbox of list) {
  checkbox.checked = true;
}
```

Browsers also support the iterator method ([forEach()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/forEach)) as well as [entries()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/entries), [values()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/values), and [keys()](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/keys).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NodeList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NodeList)
