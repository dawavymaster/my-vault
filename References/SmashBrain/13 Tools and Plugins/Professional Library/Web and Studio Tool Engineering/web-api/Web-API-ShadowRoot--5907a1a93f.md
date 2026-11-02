---
title: MDN — ShadowRoot
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1a9447b76f1f48872b873c3e7d5cc8346ba9ae5ad751ab28d4adac606bf6556c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 698
---

# MDN — ShadowRoot

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ShadowRoot`

## Reference text

The **`ShadowRoot`** interface of the [Shadow DOM API](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) is the root node of a DOM subtree that is rendered separately from a document's main DOM tree.

You can retrieve a reference to an element's shadow root using its [Element.shadowRoot](Web-API-Element-shadowRoot--b736c65181.md) property, provided it was created using [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) with the `mode` option set to `open`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot)

## Instance properties

- [ShadowRoot.activeElement](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/activeElement) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) within the shadow tree that has focus.
- [ShadowRoot.adoptedStyleSheets](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md)
  - : Add an array of constructed stylesheets to be used by the shadow DOM subtree.
    These may be shared with other DOM subtrees that share the same parent [Document](Web-API-Document--50ea3a2869.md) node, and the document itself.
- [ShadowRoot.clonable](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/clonable) *[read-only]*
  - : A boolean that indicates whether the shadow root is clonable.
- [ShadowRoot.customElementRegistry](Web-API-ShadowRoot-customElementRegistry--0af898fe28.md) *[read-only]*
  - : Returns the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object associated with this shadow root, or `null` if one has not been set.
- [ShadowRoot.delegatesFocus](Web-API-ShadowRoot-delegatesFocus--2359af4c5d.md) *[read-only]*
  - : A boolean that indicates whether the shadow root delegates focus if a non-focusable node is selected.
- [ShadowRoot.fullscreenElement](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/fullscreenElement) *[read-only]*
  - : The element that's currently in fullscreen mode for this shadow tree.
- [ShadowRoot.host](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/host) *[read-only]*
  - : Returns a reference to the DOM element the `ShadowRoot` is attached to.
- [ShadowRoot.innerHTML](Web-API-ShadowRoot-innerHTML--3aa0ddb1f7.md)
  - : Sets or returns a reference to the DOM tree inside the `ShadowRoot`.
- [ShadowRoot.mode](Web-API-ShadowRoot-mode--2d105d6d07.md) *[read-only]*
  - : The mode of the `ShadowRoot`, either `open` or `closed`.
    This defines whether or not the shadow root's internal features are accessible from JavaScript.
- [ShadowRoot.pictureInPictureElement](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/pictureInPictureElement) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) within the shadow tree that is currently being presented in picture-in-picture mode.
- [ShadowRoot.pointerLockElement](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/pointerLockElement) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) set as the target for mouse events while the pointer is locked.
    `null` if lock is pending, pointer is unlocked, or if the target is in another tree.
- `ShadowRoot.referenceTarget` *[experimental]* [Upstream template: non-standard_inline]
  - : A nullable string value that indicates the effective target of any element reference made against the shadow host from outside the host element. The value should be the ID of an element inside the shadow DOM. If set, target references to the host element from outside the shadow DOM will cause the referenced target element to become the effective target of the reference to the host element.
- [ShadowRoot.serializable](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/serializable) *[read-only]*
  - : A boolean that indicates whether the shadow root is serializable.
    A serializable shadow root inside an element will be serialized by [Element.getHTML()](Web-API-Element-getHTML--e715cb0078.md) or [ShadowRoot.getHTML()](Web-API-ShadowRoot-getHTML--3371d61665.md) when its [`options.serializableShadowRoots`](Web-API-Element-getHTML--e715cb0078.md) parameter is set `true`.
    This is set when the shadow root is created.
- [ShadowRoot.slotAssignment](Web-API-ShadowRoot-slotAssignment--8db92578a2.md) *[read-only]*
  - : Returns a string containing the type of slot assignment, either `manual` or `named`.
- [ShadowRoot.styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/styleSheets) *[read-only]*
  - : Returns a [StyleSheetList](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheetList) of [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) objects for stylesheets explicitly linked into, or embedded in a shadow tree.

## Instance methods

- [ShadowRoot.getAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/getAnimations)
  - : Returns an array of all [Animation](Web-API-Animation--17408d4e35.md) objects currently in effect, whose target elements are descendants of the shadow tree.
- [ShadowRoot.getSelection()](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/getSelection) [Upstream template: Non-standard_Inline]
  - : Returns a [Selection](Web-API-Selection--72c9e5cc5c.md) object representing the range of text selected by the user, or the current position of the caret.
- [ShadowRoot.elementFromPoint()](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/elementFromPoint) [Upstream template: Non-standard_Inline]
  - : Returns the topmost element at the specified coordinates.
- [ShadowRoot.elementsFromPoint()](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/elementsFromPoint) [Upstream template: Non-standard_Inline]
  - : Returns an array of all elements at the specified coordinates.
- [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md)
  - : Provides an XSS-safe method to parse and sanitize a string of HTML into a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), which then replaces the existing tree in the shadow DOM.
- [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)
  - : Parses a string of HTML into a document fragment, without sanitization, which then replaces the shadowroot's original subtree. The HTML string may include declarative shadow roots, which would be parsed as template elements the HTML was set using [`ShadowRoot.innerHTML`](Web-API-ShadowRoot-innerHTML--3aa0ddb1f7.md).

## Events

The following events are available to `ShadowRoot` via event bubbling from [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md):

- `HTMLSlotElement` [slotchange](Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md) event
  - : An event fired when the node(s) contained in that slot change.

## Examples

The following snippets are taken from our [life-cycle-callbacks](https://github.com/mdn/web-components-examples/tree/main/life-cycle-callbacks) example ([see it live also](https://mdn.github.io/web-components-examples/life-cycle-callbacks/)), which creates an element that displays a square of a size and color specified in the element's attributes.

Inside the `<custom-square>` element's class definition we include some life cycle callbacks that make a call to an external function, `updateStyle()`, which actually applies the size and color to the element. You'll see that we are passing it `this` (the custom element itself) as a parameter.

```js
class Square extends HTMLElement {
  // …
  connectedCallback() {
    console.log("Custom square element added to page.");
    updateStyle(this);
  }

  attributeChangedCallback(name, oldValue, newValue) {
    console.log("Custom square element attributes changed.");
    updateStyle(this);
  }
  // …
}
```

In the `updateStyle()` function itself, we get a reference to the shadow DOM using [Element.shadowRoot](Web-API-Element-shadowRoot--b736c65181.md).
From here we use standard DOM traversal techniques to find the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element inside the shadow DOM and then update the CSS found inside it:

```js
function updateStyle(elem) {
  const shadow = elem.shadowRoot;
  const childNodes = shadow.childNodes;
  for (const node of childNodes) {
    if (node.nodeName === "STYLE") {
      node.textContent = `
div {
  width: ${elem.getAttribute("l")}px;
  height: ${elem.getAttribute("l")}px;
  background-color: ${elem.getAttribute("c")};
}
      `;
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot)

## See also

- [Using the shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [Web components](Web-API-Web_components--580fd5e452.md)
