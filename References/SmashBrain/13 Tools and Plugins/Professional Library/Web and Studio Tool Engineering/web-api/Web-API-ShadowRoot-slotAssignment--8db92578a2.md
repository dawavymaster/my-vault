---
title: 'MDN — ShadowRoot: slotAssignment property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/slotAssignment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4849916fa5d82f1af5ec38a47ca4d4e2433d21a3b313f2ba29d87afbae487229
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — ShadowRoot: slotAssignment property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [HTMLSlotElement: assign() method](Web-API-HTMLSlotElement-assign--91e61d1a85.md) · [HTMLTemplateElement: shadowRootSlotAssignment property](Web-API-HTMLTemplateElement-shadowRootSlotAssignment--d916c0f376.md) · [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) · [`<slot>` HTML web component slot element](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) · [`<template>` HTML content template element](../web-html/Web-HTML-Reference-Elements-template--d459404402.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/slotAssignment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/slotassignment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/slotassignment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ShadowRoot.slotAssignment`

## Reference text

The read-only **`slotAssignment`** property of the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) interface returns the _slot assignment mode_ for the shadow DOM tree. Nodes are either automatically assigned based on name matching (`named`) or manually assigned (`manual`).

The value of this property is defined using the `slotAssignment` option when calling [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or using the [`shadowrootslotassignment`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute on a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element when declaratively creating a shadow root.

## Value

A string that can be one of:

- `named`
  - : Elements are automatically assigned to [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) elements within this shadow root.
    Any top-level children of the host with a `slot` attribute that matches the `name` attribute of a `<slot>` within this shadow root will be assigned to that slot.
    Any top-level children of the host with no `slot` attribute will be assigned to a `<slot>` with no `name` attribute (the "default slot"), if one is present.
- `manual`
  - : Elements are not automatically assigned to [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) elements.
    Instead, they must be manually assigned with [HTMLSlotElement.assign()](Web-API-HTMLSlotElement-assign--91e61d1a85.md).

## Examples

### Basic usage

In the example below, the `assign()` method is used to display the correct tab in a tabbed application.
The function is called and passed the panel to show, which is then assigned to the slot.
We test if the `slotAssignment` is `named` to prevent an exception from being raised when [HTMLSlotElement.assign()](Web-API-HTMLSlotElement-assign--91e61d1a85.md) is called.

```js
function UpdateDisplayTab(elem, tabIdx) {
  const shadow = elem.shadowRoot;

  // This test is usually not needed, but can be useful when debugging
  if (shadow.slotAssignment === "named") {
    console.error(
      "Trying to manually assign a slot on an automatically-assigned (named) slot",
    );
  }
  const slot = shadow.querySelector("slot");
  const panels = elem.querySelectorAll("tab-panel");
  if (panels.length && tabIdx && tabIdx <= panels.length) {
    slot.assign(panels[tabIdx - 1]);
  } else {
    slot.assign();
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/slotAssignment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/slotAssignment)

## See also

- [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md)
- [HTMLSlotElement.assign()](Web-API-HTMLSlotElement-assign--91e61d1a85.md)
- [`shadowrootslotassignment`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the `<template>` element
- [HTMLTemplateElement.shadowRootSlotAssignment](Web-API-HTMLTemplateElement-shadowRootSlotAssignment--d916c0f376.md)
