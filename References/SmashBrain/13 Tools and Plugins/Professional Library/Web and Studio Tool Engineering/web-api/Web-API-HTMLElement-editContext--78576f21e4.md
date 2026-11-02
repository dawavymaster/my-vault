---
title: 'MDN — HTMLElement: editContext property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/editContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 01008b0650731b7c378e7e93c1a7f2fbd7c49fe3cd07a26b450994c3c6ca71b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 488
upstream_status:
- experimental
---

# MDN — HTMLElement: editContext property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<article>` HTML article contents element](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/editContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/editcontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/editcontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.editContext`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/editContext)

The **`editContext`** property of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface gets and sets an element's associated [EditContext](Web-API-EditContext--f8c8ebdf32.md) object.

The [EditContext API](https://developer.mozilla.org/en-US/docs/Web/API/EditContext%20API) can be used to build rich text editors on the web that support advanced text input experiences, such as [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) composition, emoji picker, or any other platform-specific editing-related UI surfaces.

## Value

An [EditContext](Web-API-EditContext--f8c8ebdf32.md) object or `null`.

### Possible elements

Setting the `editContext` property only works on certain types of elements:

- One of these HTML elements: [`<article>`](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md), [`<aside>`](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md), [`<blockquote>`](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md), [`<body>`](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md), [`<div>`](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), [`<footer>`](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md), [`<h1>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [`<h2>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [`<h3>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [`<h4>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [`<h5>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [`<h6>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [`<header>`](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [`<main>`](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md), [`<nav>`](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [`<p>`](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), [`<section>`](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md), or [`<span>`](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md).
- A valid [custom element](Web-API-Web_components-Using_custom_elements--210be53cd4.md).
- A [`<canvas>`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.

If you try to set the `editContext` property on an element that is not one of the above, a `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown.

### Element association

Setting the `editContext` property of an element to an [EditContext](Web-API-EditContext--f8c8ebdf32.md) instance associates that element with the `EditContext` instance.

The association is one-to-one:

- An element can only be associated to one `EditContext` instance.
- An `EditContext` instance can only be associated to one element.

If you try to associate an already associated `EditContext` instance to a different element, a [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown.

If you try to associate an other `EditContext` instance to an element that's already associated, a [DOMException](Web-API-DOMException--e2b088cb9e.md) is also thrown.

To check whether an element is associated with an `EditContext` instance already, use the [EditContext.attachedElements()](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/attachedElements) method.

### Garbage collection

An `EditContext` instance will keep its associated element alive if it has other live references, even if the associated element is removed from the DOM.

If you want to make sure the element is garbage collected, clear the `editContext` property of the element.

## Examples

### Setting an element's `editContext` property

This example shows how to set the `editContext` property of a `<canvas>` element to a new `EditContext` instance in order to make the element editable.

```html
<canvas id="editor-canvas"></canvas>
```

```js
const canvas = document.getElementById("editor-canvas");
const editContext = new EditContext();
canvas.editContext = editContext;
```

### Clearing an element's `editContext` property

This example shows how to clear the `editContext` property of an editable `<canvas>` element in order to safely remove the element from the DOM.

```html
<canvas id="editor-canvas"></canvas>
```

```js
// Create the EditContext and associate it with the canvas element.
const canvas = document.getElementById("editor-canvas");
const editContext = new EditContext();
canvas.editContext = editContext;

// Later, clear the editContext property, and remove the element.
canvas.editContext = null;
canvas.remove();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/editContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/editContext)

## See also

- The [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface.
