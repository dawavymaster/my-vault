---
title: MDN — CustomElementRegistry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 286675c0b296094485c21f49e5cff487663124ba60391319f400b10abd68f28b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — CustomElementRegistry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry: CustomElementRegistry() constructor](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) · [CustomElementRegistry: define() method](Web-API-CustomElementRegistry-define--0106b8e4eb.md) · [CustomElementRegistry: initialize() method](Web-API-CustomElementRegistry-initialize--c4c520768c.md) · [CustomElementRegistry: upgrade() method](Web-API-CustomElementRegistry-upgrade--193174972a.md) · [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/customelementregistry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CustomElementRegistry`

## Reference text

The **`CustomElementRegistry`** interface provides methods for registering custom elements and querying registered elements. To get an instance of it, use the [window.customElements](https://developer.mozilla.org/en-US/docs/Web/API/window/customElements) property. To create a scoped registry, use the [CustomElementRegistry()](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md) constructor.

## Constructor

- [CustomElementRegistry()](Web-API-CustomElementRegistry-CustomElementRegistry--3b12b07761.md)
  - : Creates a new `CustomElementRegistry` object, for scoped usage.

## Instance methods

- [CustomElementRegistry.define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md)
  - : Defines a new [custom element](Web-API-Web_components-Using_custom_elements--210be53cd4.md).
- [CustomElementRegistry.get()](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/get)
  - : Returns the constructor for the named custom element, or [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if the custom element is not defined.
- [CustomElementRegistry.getName()](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/getName)
  - : Returns the name for the already-defined custom element, or `null` if the custom element is not defined.
- [CustomElementRegistry.upgrade()](Web-API-CustomElementRegistry-upgrade--193174972a.md)
  - : Upgrades a custom element directly, even before it is connected to its shadow root.
- [CustomElementRegistry.initialize()](Web-API-CustomElementRegistry-initialize--c4c520768c.md)
  - : Associates a scoped registry with a DOM subtree, setting the custom element registry on each inclusive descendant and upgrading any custom elements.
- [CustomElementRegistry.whenDefined()](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry/whenDefined)
  - : Returns an empty [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when a custom element becomes defined with the given name. If such a custom element is already defined, the returned promise is immediately fulfilled.

## Examples

See the [Examples](Web-API-Web_components-Using_custom_elements--210be53cd4.md) section in our [guide to using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CustomElementRegistry)
