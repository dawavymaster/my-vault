---
title: 'MDN — CustomElementRegistry: CustomElementRegistry() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/CustomElementRegistry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c07fbd1353dc4405be48a5e11080ccf853a46263f9ce79062792d3ebb6d4d3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — CustomElementRegistry: CustomElementRegistry() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: define() method](Web-API-CustomElementRegistry-define--0106b8e4eb.md) · [CustomElementRegistry: initialize() method](Web-API-CustomElementRegistry-initialize--c4c520768c.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/CustomElementRegistry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/customelementregistry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/customelementregistry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.CustomElementRegistry.CustomElementRegistry`

## Reference text

The **`CustomElementRegistry()`** constructor creates a new [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object for scoped usage.

The constructor is specifically used for creating [scoped custom element registries](Web-API-Web_components-Using_custom_elements--210be53cd4.md) that limit [custom element](Web-API-Web_components-Using_custom_elements--210be53cd4.md) definitions to a particular scope, such as an element or [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md).

> [!NOTE]
> The global `CustomElementRegistry` object associated with a [Window](Web-API-Window--0813be973f.md) is not created using this constructor; it is automatically created when the window is set up, and is accessible via the [window.customElements](https://developer.mozilla.org/en-US/docs/Web/API/window/customElements) property.

## Syntax

```js-nolint
new CustomElementRegistry()
```

### Parameters

None.

### Return value

A new [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object.

## Description

When you construct a `CustomElementRegistry` using `new CustomElementRegistry()`, the resulting registry is considered _scoped_. This means:

- Custom element definitions added to it using [define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md) are not globally available. They only apply to nodes that have been associated with this registry.
- It does not support the `extends` option in `define()` (for creating [customized built-in elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)). Attempting to use `extends` with a scoped registry throws a `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

To associate a scoped registry with a DOM subtree, you can use the [initialize()](Web-API-CustomElementRegistry-initialize--c4c520768c.md) method, pass it to [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or use the [Document.createElement()](Web-API-Document-createElement--9564d3a467.md) method's `customElementRegistry` option.

## Examples

### Creating a scoped custom element registry

This example creates a scoped registry, defines a custom element on it, and passes the registry to [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md). When HTML containing `<my-element>` is added to the shadow root, the element is upgraded using the scoped registry's definition.

```js
const myRegistry = new CustomElementRegistry();

myRegistry.define(
  "my-element",
  class extends HTMLElement {
    connectedCallback() {
      this.textContent = "Hello from scoped registry!";
    }
  },
);

const host = document.createElement("div");
document.body.appendChild(host);
const shadow = host.attachShadow({
  mode: "open",
  customElementRegistry: myRegistry,
});
shadow.innerHTML = "<my-element></my-element>";

console.log(shadow.querySelector("my-element").textContent);
// "Hello from scoped registry!"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/CustomElementRegistry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/CustomElementRegistry)

## See also

- [Scoped custom element registries](Web-API-Web_components-Using_custom_elements--210be53cd4.md) in [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- [CustomElementRegistry.initialize()](Web-API-CustomElementRegistry-initialize--c4c520768c.md)
- [CustomElementRegistry.define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md)
