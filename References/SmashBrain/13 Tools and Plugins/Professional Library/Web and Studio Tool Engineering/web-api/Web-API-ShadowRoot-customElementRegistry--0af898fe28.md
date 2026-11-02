---
title: 'MDN — ShadowRoot: customElementRegistry property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/customElementRegistry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dfe3a9a0ca90eb5ad360dd643074cbe40e71c6d5e168da30fd0f69e23aab418f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — ShadowRoot: customElementRegistry property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: CustomElementRegistry() constructor](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) · [CustomElementRegistry: initialize() method](Web-API-CustomElementRegistry-initialize--c4c520768c.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [Element: customElementRegistry property](Web-API-Element-customElementRegistry--0eb5229d6e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/customElementRegistry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/customelementregistry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/customelementregistry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ShadowRoot.customElementRegistry`

## Reference text

The **`customElementRegistry`** read-only property of the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) interface returns the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object associated with this shadow root, or `null` if one has not been set.

A shadow root's `customElementRegistry` determines which [custom element](Web-API-Web_components-Using_custom_elements--210be53cd4.md) definitions are used for upgrading elements within that shadow tree. It can be set when the shadow root is created via the `customElementRegistry` option of [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or later using [CustomElementRegistry.initialize()](Web-API-CustomElementRegistry-initialize--c4c520768c.md). Once set to a `CustomElementRegistry` object, it cannot be changed.

This property is also available on [Document](Web-API-Document--50ea3a2869.md) objects via the same [customElementRegistry](https://developer.mozilla.org/en-US/docs/Web/API/Document/customElementRegistry) property name.

## Value

A [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) object, or `null`.

## Examples

### Setting a scoped registry on a shadow root

This example creates a scoped registry with a custom element definition and passes it to [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md). The `customElementRegistry` property on the resulting shadow root reflects the scoped registry.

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

console.log(shadow.customElementRegistry === myRegistry); // true
console.log(shadow.querySelector("my-element").textContent);
// "Hello from scoped registry!"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/customElementRegistry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/customElementRegistry)

## See also

- [Document.customElementRegistry](https://developer.mozilla.org/en-US/docs/Web/API/Document/customElementRegistry)
- [Element.customElementRegistry](Web-API-Element-customElementRegistry--0eb5229d6e.md)
- [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md)
- [CustomElementRegistry()](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) constructor
- [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md)
- [Scoped custom element registries](Web-API-Web_components-Using_custom_elements--210be53cd4.md) in [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- [Using shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
