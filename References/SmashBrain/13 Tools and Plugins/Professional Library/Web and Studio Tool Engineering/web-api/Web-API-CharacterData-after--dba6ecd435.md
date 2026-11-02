---
title: 'MDN — CharacterData: after() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/after
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 431d08e2e20d9f1af881e8544ca438ab2cc09e617ec96498170dc3f6c7c2c787
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — CharacterData: after() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [CharacterData: before() method](Web-API-CharacterData-before--49dc8a7366.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/after) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/characterdata/after/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/characterdata/after/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CharacterData.after`

## Reference text

The **`after()`** method of the [CharacterData](Web-API-CharacterData--b062658bac.md) interface inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings in the children list of the `CharacterData`'s parent, just after the `CharacterData`. Strings are inserted as equivalent [Text](Web-API-Text--2792566aeb.md) nodes. Nothing happens if [parentNode](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode) is `null`.

## Syntax

```js-nolint
after(param1)
after(param1, param2)
after(param1, param2, /* …, */ paramN)
```

### Parameters

- `param1`, …, `paramN`
  - : A set of [Node](Web-API-Node--b814dc1657.md) objects or strings to insert.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when the new nodes cannot be inserted at the specified point in the hierarchy,
    that is if one of the following conditions is met:
    - If the insertion of one of the added node would lead to a cycle, that is if one of them is an ancestor of this [CharacterData](Web-API-CharacterData--b062658bac.md) node.
    - If one of the added node is not a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), a [DocumentType](Web-API-DocumentType--ba83bc53a0.md), an [Element](Web-API-Element--269bf6482f.md), or a [CharacterData](Web-API-CharacterData--b062658bac.md).
    - If this [CharacterData](Web-API-CharacterData--b062658bac.md) node is actually a [Text](Web-API-Text--2792566aeb.md) node, and its parent is a [Document](Web-API-Document--50ea3a2869.md).
    - If the parent of this [CharacterData](Web-API-CharacterData--b062658bac.md) node is a [Document](Web-API-Document--50ea3a2869.md) and one of the nodes to insert is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) with more than one [Element](Web-API-Element--269bf6482f.md) child, or that has a [Text](Web-API-Text--2792566aeb.md) child.

## Examples

The `after()` method allows you to insert new nodes after a `CharacterData` node.

```js
const h1TextNode = document.querySelector("h1").firstChild;
h1TextNode.after(" #h1");

h1TextNode.parentElement.childNodes;
// NodeList [#text "CharacterData.after()", #text " #h1"]

h1TextNode.data;
// "CharacterData.after()"
```

> [!NOTE]
> If you rather want to append text to the current node,
> the [`appendData()`](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/appendData) method lets you append to the current node's data.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/after)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/after)

## See also

- [CharacterData.appendData()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/appendData)
- [CharacterData.before()](Web-API-CharacterData-before--49dc8a7366.md)
- [DocumentType.after()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/after)
- [Element.after()](https://developer.mozilla.org/en-US/docs/Web/API/Element/after)
- [Element.append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append)
- [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md)
- [Element.insertAdjacentElement()](Web-API-Element-insertAdjacentElement--778247ff7c.md)
