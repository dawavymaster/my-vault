---
title: 'MDN — Node: removeChild() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/removeChild
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 258a1354e876fdd31b9b10fca22ca7114524c00556b50f8f286679c9f8cd760d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — Node: removeChild() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: cloneNode() method](Web-API-Node-cloneNode--b6cfc0a660.md) · [Node: replaceChild() method](Web-API-Node-replaceChild--9fb0169ee0.md) · [Memory management](../web-javascript/Web-JavaScript-Guide-Memory_management--5a65ce8083.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/removeChild) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/removechild/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/removechild/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Node.removeChild`

## Reference text

The **`removeChild()`** method of the [Node](Web-API-Node--b814dc1657.md) interface
removes a child node from the DOM and returns the removed node.

> [!NOTE]
> As long as a reference is kept on the removed child,
> it still exists in memory, but is no longer part of the DOM.
> It can still be reused later in the code.
>
> If the return value of `removeChild()` is not stored, and no other reference is kept,
> it will be [automatically deleted](../web-javascript/Web-JavaScript-Guide-Memory_management--5a65ce8083.md) from memory after a short time.

Unlike [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md) the return value preserves the `EventListener` objects associated with it.

## Syntax

```js-nolint
removeChild(child)
```

### Parameters

- `child`
  - : A [Node](Web-API-Node--b814dc1657.md) that is the child node to be removed from the DOM.

### Return value

The removed `child` node.

### Exceptions

- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `child` is not a child of the node.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `child` is `null`.

## Examples

### Simple examples

Given this HTML:

```html
<div id="parent">
  <div id="child"></div>
</div>
```

To remove a specified element when knowing its parent node:

```js
const parent = document.getElementById("parent");
const child = document.getElementById("child");
const throwawayNode = parent.removeChild(child);
```

To remove a specified element without having to specify its parent node:

```js
const node = document.getElementById("child");
if (node.parentNode) {
  node.parentNode.removeChild(node);
}
```

To remove all children from an element:

```js
const element = document.getElementById("idOfParent");
while (element.firstChild) {
  element.removeChild(element.firstChild);
}
```

### Causing a TypeError

```html
<!--Sample HTML code-->
<div id="parent"></div>
```

```js
const parent = document.getElementById("parent");
const child = document.getElementById("child");

// Throws Uncaught TypeError
const garbage = parent.removeChild(child);
```

### Causing a NotFoundError

```html
<!--Sample HTML code-->
<div id="parent">
  <div id="child"></div>
</div>
```

```js
const parent = document.getElementById("parent");
const child = document.getElementById("child");

// This first call correctly removes the node
const garbage = parent.removeChild(child);

// Second call throws NotFoundError
parent.removeChild(child);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/removeChild)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/removeChild)

## See also

- [Node.replaceChild()](Web-API-Node-replaceChild--9fb0169ee0.md)
- [Node.parentNode](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode)
- [Element.remove()](https://developer.mozilla.org/en-US/docs/Web/API/Element/remove)
- [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md)
