---
title: 'MDN — Node: insertBefore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/insertBefore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2af0b9dce0f78416f27f1d79fd0a7dce79acadbe41ecfcc4335e91813ab827a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 348
---

# MDN — Node: insertBefore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Element: insertAdjacentElement() method](Web-API-Element-insertAdjacentElement--778247ff7c.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: appendChild() method](Web-API-Node-appendChild--4f942c0924.md) · [Node: cloneNode() method](Web-API-Node-cloneNode--b6cfc0a660.md) · [Node: firstChild property](Web-API-Node-firstChild--937c463083.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/insertBefore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/insertbefore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/insertbefore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Node.insertBefore`

## Reference text

The **`insertBefore()`** method of the [Node](Web-API-Node--b814dc1657.md) interface
inserts a node before a _reference node_ as a child of a specified _parent node_.

If the given node already exists in the document,
`insertBefore()` moves it from its current position to the new position.
(That is, it will automatically be removed from its existing parent
before appending it to the specified new parent.)

This means that a node cannot be in two locations of the document simultaneously.

> [!NOTE]
> The [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md) can be used to make a copy
> of the node before appending it under the new parent. Note that the copies made with
> `cloneNode()` will not be automatically kept in sync.

If the given child is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), the entire contents of the
`DocumentFragment` are moved into the child list of the specified parent
node.

## Syntax

```js-nolint
insertBefore(newNode, referenceNode)
```

### Parameters

- `newNode`
  - : The node to be inserted.
- `referenceNode`
  - : The node before which `newNode` is inserted. If this is
    `null`, then `newNode` is inserted at the end of
    node's child nodes.
    > [!NOTE]
    > `referenceNode` is **not** an optional parameter.
    > You must explicitly pass a [Node](Web-API-Node--b814dc1657.md) or `null`.
    > Failing to provide it or passing invalid values may [behave](https://crbug.com/419780) [differently](https://bugzil.la/119489) in different browser versions.

### Return value

Returns the added child (unless `newNode` is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md),
in which case the empty [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) is returned).

### Exceptions

Pre-insert validity

## Example

### Example 1

```html
<div id="parentElement">
  <span id="childElement">foo bar</span>
</div>
```

```js
// Create the new node to insert
const newNode = document.createElement("span");

// Get a reference to the parent node
const parentDiv = document.getElementById("childElement").parentNode;

// Begin test case [ 1 ] : Existing childElement (all works correctly)
let sp2 = document.getElementById("childElement");
parentDiv.insertBefore(newNode, sp2);
// End test case [ 1 ]

// Begin test case [ 2 ] : childElement is of Type undefined
sp2 = undefined; // Non-existent node of id "childElement"
parentDiv.insertBefore(newNode, sp2); // Implicit dynamic cast to type Node
// End test case [ 2 ]

// Begin test case [ 3 ] : childElement is of Type "undefined" (string)
sp2 = "undefined"; // Non-existent node of id "childElement"
parentDiv.insertBefore(newNode, sp2); // Generates "Type Error: Invalid Argument"
// End test case [ 3 ]
```

### Example 2

```html
<div id="parentElement">
  <span id="childElement">foo bar</span>
</div>
```

```js
// Create a new, plain <span> element
const sp1 = document.createElement("span");

// Get the reference element
const sp2 = document.getElementById("childElement");
// Get the parent element
const parentDiv = sp2.parentNode;

// Insert the new element into before sp2
parentDiv.insertBefore(sp1, sp2);
```

> [!NOTE]
> There is no `insertAfter()` method.
> It can be emulated by combining the `insertBefore` method
> with [Node.nextSibling](Web-API-Node-nextSibling--8e6a68df24.md).
>
> In the previous example, `sp1` could be inserted after `sp2` using:
>
> ```js
> parentDiv.insertBefore(sp1, sp2.nextSibling);
> ```
>
> If `sp2` does not have a next sibling, then it must be the last child —
> `sp2.nextSibling` returns `null`, and `sp1` is inserted
> at the end of the child node list (immediately after `sp2`).

### Example 3

Insert an element before the first child element, using the
[firstChild](Web-API-Node-firstChild--937c463083.md) property.

```js
// Get the parent element
const parentElement = document.getElementById("parentElement");
// Get the parent's first child
const theFirstChild = parentElement.firstChild;

// Create a new element
const newElement = document.createElement("div");

// Insert the new element before the first child
parentElement.insertBefore(newElement, theFirstChild);
```

When the element does not have a first child, then `firstChild` is
`null`. The element is still appended to the parent, after the last child.

Since the parent element did not have a first child, it did not have a last child,
either. Consequently, the newly inserted element is the _only_ element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/insertBefore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/insertBefore)

## See also

- [Node.removeChild()](Web-API-Node-removeChild--aabdaded22.md)
- [Node.replaceChild()](Web-API-Node-replaceChild--9fb0169ee0.md)
- [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md)
- [Node.hasChildNodes()](https://developer.mozilla.org/en-US/docs/Web/API/Node/hasChildNodes)
- [Element.insertAdjacentElement()](Web-API-Element-insertAdjacentElement--778247ff7c.md)
- [Element.prepend()](https://developer.mozilla.org/en-US/docs/Web/API/Element/prepend)
- [Element.before()](https://developer.mozilla.org/en-US/docs/Web/API/Element/before)
- [Element.after()](https://developer.mozilla.org/en-US/docs/Web/API/Element/after)
