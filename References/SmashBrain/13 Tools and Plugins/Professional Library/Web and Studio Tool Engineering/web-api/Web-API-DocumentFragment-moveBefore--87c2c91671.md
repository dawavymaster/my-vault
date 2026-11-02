---
title: 'MDN — DocumentFragment: moveBefore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/moveBefore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 437a9ecb610ef6b697123d6fbe1652afc4a453903bacd13377f28b370be2eedb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 661
---

# MDN — DocumentFragment: moveBefore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: moveBefore() method](Web-API-Document-moveBefore--5d33e411c4.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: moveBefore() method](Web-API-Element-moveBefore--baa9b3194a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/moveBefore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentfragment/movebefore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentfragment/movebefore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DocumentFragment.moveBefore`

## Reference text

The **`moveBefore()`** method of the [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) interface moves a given [Node](Web-API-Node--b814dc1657.md) inside the invoking `DocumentFragment` as a direct child, before a given reference node.

## Syntax

```js-nolint
moveBefore(movedNode, referenceNode)
```

### Parameters

- `movedNode`
  - : A [Node](Web-API-Node--b814dc1657.md) representing the node to be moved. Note that this must be an [Element](Web-API-Element--269bf6482f.md) or a [CharacterData](Web-API-CharacterData--b062658bac.md) node.
- `referenceNode`
  - : A [Node](Web-API-Node--b814dc1657.md) that `movedNode` will be moved before, or `null`. If the value is `null`, `movedNode` is inserted at the end of the invoking `DocumentFragment`'s child nodes.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in any of the following situations:
    - The fragment and `movedNode` have different shadow-including roots (the roots returned by [getRootNode({ composed: true })](Web-API-Node-getRootNode--5ba841a814.md)).
    - The move would place a node inside itself or one of its descendants, including through a shadow tree.
    - The specified `movedNode` is not an [Element](Web-API-Element--269bf6482f.md) or [CharacterData](Web-API-CharacterData--b062658bac.md) node.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The specified `referenceNode` is not a child of the `DocumentFragment` you are calling `moveBefore()` on, that is, the fragment you are trying to move `movedNode` inside.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The second argument was not supplied.

## Description

The `moveBefore()` method moves a given node to a new place in the `DocumentFragment`. It provides similar functionality to the [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md) method, except that it doesn't remove and then reinsert the node. This means that the state of the node (which would be reset if moving it with `insertBefore()` and similar mechanisms) is preserved after the move. This includes:

- [Animation](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) and [transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) state.
- [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) loading state.
- Interactivity states (for example, [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md) and [:active](../web-css/Web-CSS-Reference-Selectors--active--c517ff6cc6.md)).
- [Fullscreen](Web-API-Fullscreen_API--d7f5a06dc0.md) element state.
- Open/close state of [popovers](Web-API-Popover_API--416c138a35.md).
- Modal state of [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements (modal dialogs will not be closed).

The play state of [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements is not included in the above list, as these elements retain their state when removed and reinserted, regardless of the mechanism used.

An ordinary `DocumentFragment` is detached. Appending it to the document transfers its children and leaves the fragment empty; it does not connect the fragment itself. The state-preserving behavior is therefore most useful on a connected [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), which inherits from `DocumentFragment`.

When observing changes to the DOM using a [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md), nodes moved with `moveBefore()` will be recorded with a [removed node](Web-API-MutationRecord-removedNodes--b5a1e171dc.md) and an [added node](Web-API-MutationRecord-addedNodes--20895135f8.md).

### `moveBefore()` constraints

There are some constraints to be aware of when using `moveBefore()`:

- It can only work when moving a node within the same shadow-including root. For an ordinary detached fragment, this means moving nodes already within that fragment. For a connected shadow root, nodes connected to the same document meet this requirement.
- It won't work if you try to move a node that is not connected to the DOM to an already connected parent, or vice versa.

In such cases, `moveBefore()` will fail with a `HierarchyRequestError` exception. If the above constraints are requirements for your particular use case, you should use [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md) instead, or use [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) to handle the errors that arise from such cases.

## Examples

### Preserving focus inside a shadow root

This example demonstrates how `moveBefore()` preserves an input's focus when moving it inside a shadow root.

#### HTML

The HTML contains a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) to host the shadow root and an [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) to display whether the input remains focused after each move.

```html live-sample___movebefore-shadow
<div id="host"></div>
<output id="status"></output>
```

#### JavaScript

The script attaches a shadow root to the `<div>` and adds an input and a paragraph to it. The input's `keydown` event listener uses `moveBefore()` to move the input after the paragraph by passing `null`, or before it by passing the paragraph as the reference node. After each move, it updates the status output with whether the input is focused.

```js live-sample___movebefore-shadow
const shadow = document.getElementById("host").attachShadow({ mode: "open" });
const status = document.getElementById("status");
const input = document.createElement("input");
input.setAttribute("aria-label", "Type here, then press Enter to move");
input.placeholder = "Press Enter to move";
const paragraph = document.createElement("p");
paragraph.textContent = "The input can move before or after this paragraph.";
shadow.append(input, paragraph);

input.addEventListener("keydown", (event) => {
  if (event.key !== "Enter" || event.isComposing) {
    return;
  }
  event.preventDefault();
  const reference = input.nextSibling === paragraph ? null : paragraph;
  shadow.moveBefore(input, reference);
  status.textContent = `Input still focused: ${shadow.activeElement === input}`;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/moveBefore)

Focus the input and press <kbd>Enter</kbd> to move it before or after the paragraph. The input remains focused.

Using [shadow.insertBefore(input, reference)](Web-API-Node-insertBefore--2ad499840a.md) instead would remove and reinsert the input, losing its focus. Ordinary reinsertion preserves the text inside the input box, but not the other states listed above.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/moveBefore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/moveBefore)

## See also

- [Document.moveBefore()](Web-API-Document-moveBefore--5d33e411c4.md)
- [Element.moveBefore()](Web-API-Element-moveBefore--baa9b3194a.md)
- [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md)
