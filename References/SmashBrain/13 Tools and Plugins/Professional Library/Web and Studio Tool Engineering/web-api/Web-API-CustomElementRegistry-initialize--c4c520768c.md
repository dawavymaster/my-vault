---
title: 'MDN — CustomElementRegistry: initialize() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/initialize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b790798aecff5551490492d077b0b6d92ab61fe0d813eec83d727196bba1b02
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
---

# MDN — CustomElementRegistry: initialize() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: CustomElementRegistry() constructor](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) · [CustomElementRegistry: define() method](Web-API-CustomElementRegistry-define--0106b8e4eb.md) · [CustomElementRegistry: upgrade() method](Web-API-CustomElementRegistry-upgrade--193174972a.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMImplementation: createHTMLDocument() method](Web-API-DOMImplementation-createHTMLDocument--8ab0609710.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/initialize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/initialize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/initialize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CustomElementRegistry.initialize`

## Reference text

The **`initialize()`** method of the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) interface associates this registry with a DOM subtree, setting the [customElementRegistry](Web-API-Element-customElementRegistry--0eb5229d6e.md) of each inclusive descendant that doesn't already have one, and attempting to upgrade any [custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) found.

## Syntax

```js-nolint
initialize(root)
```

### Parameters

- `root`
  - : A [Node](Web-API-Node--b814dc1657.md) object (typically a [Document](Web-API-Document--50ea3a2869.md), [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), or [Element](Web-API-Element--269bf6482f.md)) whose inclusive descendants will be associated with this registry.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this `CustomElementRegistry` is not scoped (i.e., not created with `new CustomElementRegistry()`) and either `root` is a [Document](Web-API-Document--50ea3a2869.md) node or `root`'s node document's [customElementRegistry](https://developer.mozilla.org/en-US/docs/Web/API/Document/customElementRegistry) is not this `CustomElementRegistry`.

## Description

When `initialize()` is called, it walks through the inclusive descendants of `root` in tree order. For each element (or `Document`/`ShadowRoot` at the root) that has a `null` [customElementRegistry](Web-API-Element-customElementRegistry--0eb5229d6e.md), it sets that registry to this `CustomElementRegistry`. It then attempts to [upgrade](Web-API-CustomElementRegistry-upgrade--193174972a.md) each element whose `customElementRegistry` matches this registry.

Once a node's `customElementRegistry` is set to a `CustomElementRegistry` object, it cannot be changed. This means `initialize()` can only set the registry on nodes where it is still `null`. However, it will still attempt to [upgrade](Web-API-CustomElementRegistry-upgrade--193174972a.md) any element whose `customElementRegistry` already matches this registry, not just elements that were freshly assigned.

Nodes have a `null` custom element registry in several situations, including:

- Documents created by [DOMImplementation.createHTMLDocument()](Web-API-DOMImplementation-createHTMLDocument--8ab0609710.md), whose custom element registry is `null` by default. Elements created within such documents also have `null` registries.
- Shadow roots created with `customElementRegistry` set to `null` via [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md).
- Declarative shadow roots created from a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element with the `shadowrootcustomelementregistry` attribute, which instructs the HTML parser to leave the shadow root's custom element registry as `null`.

## Examples

### Initializing a shadow root with a scoped registry

This example creates a shadow root without a custom element registry, adds HTML containing a custom element, and then calls `initialize()` to associate a scoped registry. The `<my-element>` element is upgraded when `initialize()` sets the registry on the shadow root and its descendants.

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

// Create the shadow DOM structure without a registry
const shadow = host.attachShadow({
  mode: "open",
  customElementRegistry: null,
});
shadow.innerHTML = "<my-element></my-element>";

// Later, associate the scoped registry and upgrade custom elements
myRegistry.initialize(shadow);

console.log(shadow.querySelector("my-element").textContent);
// "Hello from scoped registry!"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/initialize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/initialize)

## See also

- [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- [CustomElementRegistry()](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) constructor
- [CustomElementRegistry.define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md)
- [CustomElementRegistry.upgrade()](Web-API-CustomElementRegistry-upgrade--193174972a.md)
