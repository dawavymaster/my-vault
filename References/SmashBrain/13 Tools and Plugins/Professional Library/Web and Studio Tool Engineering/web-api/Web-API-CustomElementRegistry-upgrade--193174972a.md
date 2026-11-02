---
title: 'MDN — CustomElementRegistry: upgrade() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/upgrade
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad761d93cc476518eb5b6d235b604491a3b8a5d81994ce5c4ed5a7a9a0907d68
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 312
---

# MDN — CustomElementRegistry: upgrade() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: define() method](Web-API-CustomElementRegistry-define--0106b8e4eb.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [Node](Web-API-Node--b814dc1657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/upgrade) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/upgrade/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/upgrade/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CustomElementRegistry.upgrade`

## Reference text

The **`upgrade()`** method of the
[CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) interface upgrades all shadow-containing custom
elements in a [Node](Web-API-Node--b814dc1657.md) subtree, even before they are connected to the main
document.

## Syntax

```js-nolint
upgrade(root)
```

### Parameters

- `root`
  - : A [Node](Web-API-Node--b814dc1657.md) instance with shadow-containing descendant elements to upgrade. If there are no descendant elements that can be upgraded, no error is
    thrown.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

When an HTML element is parsed or created, it may use a tag name that corresponds to a [custom element](Web-API-Web_components-Using_custom_elements--210be53cd4.md) (e.g., `<my-element>`). If the custom element's class has not yet been registered with the appropriate [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) at the time the element is created, the element exists as an undefined, plain [HTMLElement](Web-API-HTMLElement--e83df8ee38.md). It looks and behaves like any unknown element — it has no special behavior, lifecycle callbacks, or custom prototype methods.

**Upgrading** is the process of retroactively promoting such an element to a full-fledged custom element once its definition becomes available. When an element is upgraded:

1. Its constructor is called, in which the `super()` call swaps the prototype to the custom element class that was registered with [define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md).
2. If the class defines [`observedAttributes`](Web-API-Web_components-Using_custom_elements--210be53cd4.md), the [`attributeChangedCallback()`](Web-API-Web_components-Using_custom_elements--210be53cd4.md) is called for each attribute that already has a value.
3. If the element is already connected, its [`connectedCallback()`](Web-API-Web_components-Using_custom_elements--210be53cd4.md) is called.
4. The `formAssociatedCallback()` and/or `formDisabledCallback()` callbacks get called if their conditions are satisfied.

Normally, elements are upgraded automatically when their definition is registered via `define()`, but only if they are already connected to the document. The `upgrade()` method is useful when you need to upgrade elements that exist in a disconnected DOM subtree (for example, elements created via [Document.createElement()](Web-API-Document-createElement--9564d3a467.md) or parsed into a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md)) before they are inserted into the document.

## Examples

Taken from the [HTML spec](https://html.spec.whatwg.org/multipage/custom-elements.html#dom-customelementregistry-upgrade):

```js
const el = document.createElement("spider-man");

class SpiderMan extends HTMLElement {}
customElements.define("spider-man", SpiderMan);

console.assert(!(el instanceof SpiderMan)); // not yet upgraded

customElements.upgrade(el);
console.assert(el instanceof SpiderMan); // upgraded!
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/upgrade)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/upgrade)
