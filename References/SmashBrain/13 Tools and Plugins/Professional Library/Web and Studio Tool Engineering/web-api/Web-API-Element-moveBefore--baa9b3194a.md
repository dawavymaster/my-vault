---
title: 'MDN — Element: moveBefore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/moveBefore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87fcfd49c2c1e14b6b4f871d28784d5a2625a4a5ecc3750da16f76712a4f99de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 971
---

# MDN — Element: moveBefore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: moveBefore() method](Web-API-Document-moveBefore--5d33e411c4.md) · [DocumentFragment: moveBefore() method](Web-API-DocumentFragment-moveBefore--87c2c91671.md) · [Element](Web-API-Element--269bf6482f.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/moveBefore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/movebefore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/movebefore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.moveBefore`

## Reference text

The **`moveBefore()`** method of the [Element](Web-API-Element--269bf6482f.md) interface moves a given [Node](Web-API-Node--b814dc1657.md) inside the invoking node as a direct child, before a given reference node.

## Syntax

```js-nolint
moveBefore(movedNode, referenceNode)
```

### Parameters

- `movedNode`
  - : A [Node](Web-API-Node--b814dc1657.md) representing the node to be moved. Note that this must be an [Element](Web-API-Element--269bf6482f.md) or a [CharacterData](Web-API-CharacterData--b062658bac.md) node.
- `referenceNode`
  - : A [Node](Web-API-Node--b814dc1657.md) that `movedNode` will be moved before, or `null`. If the value is `null`, `movedNode` is inserted at the end of the invoking node's child nodes.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in any of the following situations:
    - The specified `movedNode` is not part of the DOM, and you are trying to move it inside a node that is part of the DOM, or vice versa.
    - The specified `movedNode` is an ancestor of the Element `moveBefore()` is being called on.
    - You are trying to move `movedNode` between two different documents.
    - The specified `movedNode` is not an [Element](Web-API-Element--269bf6482f.md) or [CharacterData](Web-API-CharacterData--b062658bac.md) node.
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

### `moveBefore()` constraints

There are some constraints to be aware of when using `moveBefore()`:

- It can only work when moving a node within the same document.
- It won't work if you try to move a node that is not connected to the DOM to an already connected parent, or vice versa.

In such cases, `moveBefore()` will fail with a `HierarchyRequestError` exception. If the above constraints are requirements for your particular use case, you should use [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md) instead, or use [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) to handle the errors that arise from such cases.

### Moving custom elements while preserving state

Each time a [custom element's](Web-API-Web_components-Using_custom_elements--210be53cd4.md) position in the DOM is updated via `Element.moveBefore()`, or similar methods such as [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md), its `disconnectedCallback()` and `connectedCallback()` lifecycle callbacks are fired. Since these callbacks are typically used to implement any required initialization or cleanup code to run at the start or end of the element's lifecycle, running them when the element is moved (rather than removed or inserted) may cause problems with its state.

You can use the `connectedMoveCallback()` callback to preserve a custom element's state. When using `moveBefore()` to move a custom element, `connectedMoveCallback()` is run instead of `connectedCallback()` and `disconnectedCallback()`.

See [Moving custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) for further information.

## Examples

### Basic `moveBefore()` usage

In this demo we illustrate basic usage of `moveBefore()`.

#### HTML

The HTML features an [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) element containing a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element and two [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) elements. The `<div>` contains a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), which we later use to move it.

```html live-sample___movebefore-basic
<article id="wrapper">
  <div id="mover">
    <button>Move me!</button>
  </div>
  <section id="section1">
    <h2>Section 1</h2>
  </section>
  <section id="section2">
    <h2>Section 2</h2>
  </section>
</article>
```

#### CSS

We provide some rudimentary styling for the look and feel and spacing of the boxes, and use [flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) to center their content.

```css live-sample___movebefore-basic
#section1,
#section2,
#mover {
  width: 200px;
  height: 80px;
  border: 5px solid rgb(0 0 0 / 0.25);
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
}

#section1,
#section2 {
  background-color: hotpink;
}

#mover {
  background-color: orange;
}
```

#### JavaScript

In our script, we attach a click event listener to the `<button>` via [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md). When the button is clicked, we check whether the [nextElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/nextElementSibling) of our `mover` `<div>` is the first `<section>` element. If so, we invoke `moveBefore()` on the `wrapper` `<article>` and specify to move the `<div>` before the second `<section>`. If not, we use `moveBefore()` to move the `<div>` before the first `<section>`.

```js live-sample___movebefore-basic
const wrapper = document.getElementById("wrapper");
const section1 = document.getElementById("section1");
const section2 = document.getElementById("section2");
const mover = document.getElementById("mover");
const moveBtn = document.querySelector("button");

moveBtn.addEventListener("click", () => {
  if (mover.nextElementSibling === section1) {
    wrapper.moveBefore(mover, section2);
  } else {
    wrapper.moveBefore(mover, section1);
  }
});
```

#### Result

The rendered example looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/moveBefore)

Try clicking the `<button>` a few times and note how it toggles between the two positions.

### Demonstrating state preservation

In this demo we provide multiple mechanisms to move a `<div>` element containing a YouTube embed between two different containers, demonstrating how `moveBefore()` preserves the play state of the embed, but the other mechanisms do not.

#### HTML

The HTML features an [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) element containing two [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) elements. The first `<section>` element contains a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element containing the YouTube embed code. We also have a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element containing three [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements, to which we will add functionality to move the embed `<div>` between sections via JavaScript later on.

```html live-sample___movebefore-state
<article id="wrapper">
  <section id="section1">
    <div id="mover">
      <iframe
        width="300"
        height="200"
        src="https://www.youtube.com/embed/XvoENpR9cCQ?si=o2i6MvxugD-O5yyv"
        title="YouTube video player"
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
        referrerpolicy="strict-origin-when-cross-origin"
        allowfullscreen></iframe>
    </div>
  </section>
  <section id="section2"></section>
</article>
<div id="controls">
  <button id="move-before">move with <code>moveBefore()</code></button>
  <button id="insertbefore">move with <code>insertBefore()</code></button>
  <button id="prepend">move with <code>prepend()</code></button>
</div>
```

#### CSS

We use [flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) for the layout to make the two `<section>` elements sit side-by-side, and space the buttons evenly inside the `controls` `<div>`.

```css live-sample___movebefore-state
#wrapper,
#controls {
  width: 100%;
  display: flex;
}

#wrapper {
  margin-bottom: 10px;
}

iframe {
  border: none;
}

section {
  flex: 1;
  padding: 10px;
}

#controls {
  display: flex;
  justify-content: space-around;
}

#section1 {
  background-color: hotpink;
}

#section2 {
  background-color: orange;
}

#mover {
  max-width: 100%;
  background-color: black;
}
```

#### JavaScript

In our script, we attach `click` event listeners to each `<button>` via [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md). When the buttons are clicked, we check which `<section>` element is the [parentElement](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentElement) of our embed `<div>`, and then use the relevant function (`moveBefore()`, [insertBefore()](Web-API-Node-insertBefore--2ad499840a.md), or [prepend()](https://developer.mozilla.org/en-US/docs/Web/API/Element/prepend)) to move it inside the _other_ `<section>` element.

```js live-sample___movebefore-state
const section1 = document.getElementById("section1");
const section2 = document.getElementById("section2");
const mover = document.getElementById("mover");
const moveBeforeBtn = document.getElementById("move-before");
const insertbeforeBtn = document.getElementById("insertbefore");
const prependBtn = document.getElementById("prepend");

moveBeforeBtn.addEventListener("click", () => {
  if (mover.parentElement === section1) {
    section2.moveBefore(mover, null);
  } else {
    section1.moveBefore(mover, null);
  }
});

insertbeforeBtn.addEventListener("click", () => {
  if (mover.parentElement === section1) {
    section2.insertBefore(mover, null);
  } else {
    section1.insertBefore(mover, null);
  }
});

prependBtn.addEventListener("click", () => {
  if (mover.parentElement === section1) {
    section2.prepend(mover);
  } else {
    section1.prepend(mover);
  }
});
```

#### Result

The rendered example looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/moveBefore)

Try playing the YouTube embed and then clicking each `<button>` a couple of times to toggle the `<div>` element screen position from left to right. Note how, in the case of `insertBefore()` and `prepend()`, the embed state is reset after each move so it needs to be restarted. However, in the case of `moveBefore()`, the state is preserved after each move.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/moveBefore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/moveBefore)

## See also

- [Document.moveBefore()](Web-API-Document-moveBefore--5d33e411c4.md)
- [DocumentFragment.moveBefore()](Web-API-DocumentFragment-moveBefore--87c2c91671.md)
- [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md)
