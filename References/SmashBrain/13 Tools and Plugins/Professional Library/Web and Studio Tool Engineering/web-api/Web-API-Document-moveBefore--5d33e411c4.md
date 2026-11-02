---
title: 'MDN — Document: moveBefore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/moveBefore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad626065c1b1f54b47be307e44d660712acf64cdd3a9edfbcfdd8ab1d59a38f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 634
---

# MDN — Document: moveBefore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment: moveBefore() method](Web-API-DocumentFragment-moveBefore--87c2c91671.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/moveBefore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/movebefore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/movebefore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.moveBefore`

## Reference text

The **`moveBefore()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface moves a given [Node](Web-API-Node--b814dc1657.md) inside the `Document` DOM node as a direct child, before a given reference node.

## Syntax

```js-nolint
moveBefore(movedNode, referenceNode)
```

### Parameters

- `movedNode`
  - : A [Node](Web-API-Node--b814dc1657.md) representing the node to be moved. Note that this must be an [Element](Web-API-Element--269bf6482f.md) or a [CharacterData](Web-API-CharacterData--b062658bac.md) node.
- `referenceNode`
  - : A [Node](Web-API-Node--b814dc1657.md) that `movedNode` will be moved before, or `null`. If the value is `null`, `movedNode` is inserted at the end of the `Document`'s child nodes.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in any of the following situations:
    - The specified `movedNode` is not part of this document.
    - The specified `movedNode` is not an [Element](Web-API-Element--269bf6482f.md) or [CharacterData](Web-API-CharacterData--b062658bac.md) node.
    - You are trying to move `movedNode` before the document's [doctype](https://developer.mozilla.org/en-US/docs/Glossary/doctype) (represented by a [DocumentType](Web-API-DocumentType--ba83bc53a0.md) object).
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified `referenceNode` is not a child of the node you are calling `moveBefore()` on, that is, the node you are trying to move `movedNode` inside.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The second argument was not supplied.

## Description

The `moveBefore()` method moves a given node to a new place in the DOM. It provides similar functionality to the [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md) method, except that it doesn't remove and then reinsert the node. This means that the state of the node (which would be reset if moving it with `insertBefore()` and similar mechanisms) is preserved after the move. This includes:

- [Animation](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) and [transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) state.
- [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) loading state.
- Interactivity states (for example, [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md) and [:active](../web-css/Web-CSS-Reference-Selectors--active--c517ff6cc6.md)).
- [Fullscreen](Web-API-Fullscreen_API--d7f5a06dc0.md) element state.
- Open/close state of [popovers](Web-API-Popover_API--416c138a35.md).
- Modal state of [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements (modal dialogs will not be closed).

The play state of [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements is not included in the above list, as these elements retain their state when removed and reinserted, regardless of the mechanism used.

When observing changes to the DOM using a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md), nodes moved with `moveBefore()` will be recorded with a [removed node](Web-API-MutationRecord-removedNodes--b5a1e171dc.md) and an [added node](Web-API-MutationRecord-addedNodes--20895135f8.md).

The `moveBefore()` method is not particularly useful when invoked on the `Document` node. There are some non-element uses for it, for example you could use `moveBefore()` to move comment nodes around the root of the `Document`. However, you are much more likely to find a use for invoking it on an individual `DocumentFragment` or `Element` — see [DocumentFragment.moveBefore()](Web-API-DocumentFragment-moveBefore--87c2c91671.md) and [Element.moveBefore()](Web-API-Element-moveBefore--baa9b3194a.md).

### `moveBefore()` constraints

There are some constraints to be aware of when using `moveBefore()`:

- It can only work when moving a node within the same document.
- It won't work if you try to move a node that is not connected to the DOM to an already connected parent, or vice versa.

In such cases, `moveBefore()` will fail with a `HierarchyRequestError` exception. If the above constraints are requirements for your particular use case, you should use [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md) instead, or use [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) to handle the errors that arise from such cases.

## Examples

### Moving a comment node with `moveBefore()`

In this demo we show how to use `document.moveBefore()` to move a comment node within the DOM.

#### HTML

The HTML is a minimal template that features a comment inside the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md).

```html live-sample___movebefore-comment
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>document.moveBefore() example</title>
  </head>
  <body>
    <!-- This comment should be at the end of the document -->
    <p>Some content</p>
  </body>
</html>
```

#### JavaScript

In our script, we loop through all the [childNodes](Web-API-Node-childNodes--569be46329.md) of the `<body>` element. When we find a node with a [nodeType](Web-API-Node-nodeType--84db99d461.md) value of `8` (which indicates a comment node), we store a reference to it inside a variable called `commentNode`. We then invoke `document.moveBefore()`, specifying that we want to move the comment node, and specifying a second argument of `null` to insert our comment the end of the `Document`'s child nodes.

```js live-sample___movebefore-comment
let commentNode;

for (node of document.querySelector("body").childNodes) {
  if (node.nodeType === 8) {
    commentNode = node;
  }
}

document.moveBefore(commentNode, null);
```

#### Result

The rendered example looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/moveBefore)

If you inspect the example with your browser's developer tools, you'll notice that the comment has been moved to the end of the document, after the closing `</html>` tag.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/moveBefore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/moveBefore)

## See also

- [DocumentFragment.moveBefore()](Web-API-DocumentFragment-moveBefore--87c2c91671.md)
- [Element.moveBefore()](Web-API-Element-moveBefore--baa9b3194a.md)
- [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md)
