---
title: 'MDN — Element: customElementRegistry property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/customElementRegistry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b0414fe89c2fd7d0489ae76b47c7b4d7c5e6de80ced1a9cc69cfca0379555b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — Element: customElementRegistry property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: upgrade() method](Web-API-CustomElementRegistry-upgrade--193174972a.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [Element](Web-API-Element--269bf6482f.md) · [ShadowRoot: customElementRegistry property](Web-API-ShadowRoot-customElementRegistry--0af898fe28.md) · [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/customElementRegistry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/customelementregistry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/customelementregistry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.customElementRegistry`

## Reference text

The **`customElementRegistry`** read-only property of the [Element](Web-API-Element--269bf6482f.md) interface returns the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object associated with this element, or `null` if one has not been set.

An element's `customElementRegistry` is set when the element is created (for example, via [Document.createElement()](Web-API-Document-createElement--9564d3a467.md) with the `customElementRegistry` option, or when parsed in a context that has a scoped registry). Once set to a `CustomElementRegistry` object, it cannot be changed. The registry determines which [custom element](Web-API-Web_components-Using_custom_elements--210be53cd4.md) definitions are used when the element is [upgraded](Web-API-CustomElementRegistry-upgrade--193174972a.md).

## Value

A [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object, or `null`.

## Examples

### Accessing an element's custom element registry

This example creates a scoped registry, attaches it to a shadow root, and then reads back the `customElementRegistry` property from an element inside the shadow tree to confirm it matches the scoped registry.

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

const el = shadow.querySelector("my-element");
console.log(el.customElementRegistry === myRegistry); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/customElementRegistry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/customElementRegistry)

## See also

- [Document.customElementRegistry](https://developer.mozilla.org/en-US/docs/Web/API/Document/customElementRegistry)
- [ShadowRoot.customElementRegistry](Web-API-ShadowRoot-customElementRegistry--0af898fe28.md)
- [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md)
- [Scoped custom element registries](Web-API-Web_components-Using_custom_elements--210be53cd4.md) in [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
