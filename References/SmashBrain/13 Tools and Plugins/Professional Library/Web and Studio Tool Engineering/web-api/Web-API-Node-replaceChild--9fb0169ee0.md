---
title: 'MDN — Node: replaceChild() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/replaceChild
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80cb1ac705172cbc5e7ecee7cbe45e7d2600fc1f19fc8c77c9fd8ab8aa51e91a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — Node: replaceChild() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/replaceChild) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/replacechild/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/replacechild/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Node.replaceChild`

## Reference text

The **`replaceChild()`** method of the [Node](Web-API-Node--b814dc1657.md) interface replaces a child node within the given (parent) node.

## Syntax

```js-nolint
replaceChild(newChild, oldChild)
```

### Parameters

- `newChild`
  - : The new node to replace `oldChild`.
    > [!WARNING]
    > If the new node is already present somewhere else in the DOM, it is first removed from that position.
- `oldChild`
  - : The child to be replaced.

> [!NOTE]
> The parameter order, _new_ before _old_, is unusual.
> [`Element.replaceWith()`](https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceWith), applying only to nodes that are elements,
> may be easier to read and use.

### Return value

The replaced [Node](Web-API-Node--b814dc1657.md). This is the same node as `oldChild`.

### Exceptions

- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when the constraints of the DOM tree are violated, that is if one of the following cases occurs:
    - If the parent of `oldChild` is not a [Document](Web-API-Document--50ea3a2869.md), [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), or an [Element](Web-API-Element--269bf6482f.md).
    - If the replacement of `oldChild` by `newChild` would lead to a cycle, that is if `newChild` is an ancestor of the node.
    - If `newChild` is not a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), a [DocumentType](Web-API-DocumentType--ba83bc53a0.md), an [Element](Web-API-Element--269bf6482f.md), or a [CharacterData](Web-API-CharacterData--b062658bac.md).
    - If the current node is a [Text](Web-API-Text--2792566aeb.md), and its parent is a [Document](Web-API-Document--50ea3a2869.md).
    - If the current node is a [DocumentType](Web-API-DocumentType--ba83bc53a0.md) and its parent is _not_ a [Document](Web-API-Document--50ea3a2869.md), as a _doctype_ should always be a direct descendant of a _document_.
    - If the parent of the node is a [Document](Web-API-Document--50ea3a2869.md) and `newChild` is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) with more than one [Element](Web-API-Element--269bf6482f.md) child, or that has a [Text](Web-API-Text--2792566aeb.md) child.
    - If the replacement of `oldChild` by `newChild` would lead to [Document](Web-API-Document--50ea3a2869.md) with more than one [Element](Web-API-Element--269bf6482f.md) as child.
    - If the replacement of `oldChild` by `newChild` would lead to the presence of an [Element](Web-API-Element--269bf6482f.md) node before a [DocumentType](Web-API-DocumentType--ba83bc53a0.md) node.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the parent of `oldChild` is not the current node.

## Example

```js
// Given:
// <div>
//  <span id="childSpan">foo bar</span>
// </div>

// Create an empty element node
// without an ID, any attributes, or any content
const sp1 = document.createElement("span");

// Give it an id attribute called 'newSpan'
sp1.id = "newSpan";

// Create some content for the new element.
const sp1Content = document.createTextNode("new replacement span element.");

// Apply that content to the new element
sp1.appendChild(sp1Content);

// Build a reference to the existing node to be replaced
const sp2 = document.getElementById("childSpan");
const parentDiv = sp2.parentNode;

// Replace existing node sp2 with the new span element sp1
parentDiv.replaceChild(sp1, sp2);

// Result:
// <div>
//   <span id="newSpan">new replacement span element.</span>
// </div>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/replaceChild)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/replaceChild)

## See also

- [Node.removeChild](Web-API-Node-removeChild--aabdaded22.md)
- [Element.replaceWith](https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceWith)
