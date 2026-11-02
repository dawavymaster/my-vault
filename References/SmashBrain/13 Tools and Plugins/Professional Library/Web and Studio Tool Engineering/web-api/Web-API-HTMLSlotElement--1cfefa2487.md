---
title: MDN — HTMLSlotElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLSlotElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2c3adad133381a474cf8802c607dbd8a1eb833d032d57f02a295f558118ccbe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 320
---

# MDN — HTMLSlotElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLSlotElement: assign() method](Web-API-HTMLSlotElement-assign--91e61d1a85.md) · [HTMLSlotElement: assignedNodes() method](Web-API-HTMLSlotElement-assignedNodes--54ccc9b467.md) · [HTMLSlotElement: slotchange event](Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md) · [Using shadow DOM](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSlotElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlslotelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlslotelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLSlotElement`

## Reference text

The **`HTMLSlotElement`** interface of the [Shadow DOM API](Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) enables access to the name and assigned nodes of an HTML [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSlotElement)

## Instance properties

_Also inherits properties from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLSlotElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSlotElement/name)
  - : A string used to get and set the slot's name.

## Instance methods

_Also inherits methods from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLSlotElement.assign()](Web-API-HTMLSlotElement-assign--91e61d1a85.md)
  - : Sets the manually assigned nodes for this slot to the given nodes.
- [HTMLSlotElement.assignedNodes()](Web-API-HTMLSlotElement-assignedNodes--54ccc9b467.md)
  - : Returns a sequence of the nodes assigned to this slot. If the `flatten` option is set to `true`, it returns a sequence of both the nodes assigned to this slot, and the nodes assigned to any other slots that are descendants of this slot. If no assigned nodes are found, it returns the slot's fallback content.
- [HTMLSlotElement.assignedElements()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSlotElement/assignedElements)
  - : Returns a sequence of the elements assigned to this slot (and no other nodes). If the `flatten` option is set to `true`, it returns a sequence of both the elements assigned to this slot, and the elements assigned to any other slots that are descendants of this slot. If no assigned elements are found, it returns the slot's fallback content.

## Events

_Also inherits events from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [slotchange](Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md)
  - : Fired on an `HTMLSlotElement` instance ([`<slot>`](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element) when the node(s) contained in that slot change.

## Examples

The following snippet is taken from our [slotchange example](https://github.com/mdn/web-components-examples/tree/main/slotchange) ([see it live also](https://mdn.github.io/web-components-examples/slotchange/)).

```js
let slots = this.shadowRoot.querySelectorAll("slot");
slots[1].addEventListener("slotchange", (e) => {
  let nodes = slots[1].assignedNodes();
  console.log(
    `Element in Slot "${slots[1].name}" changed to "${nodes[0].outerHTML}".`,
  );
});
```

Here we grab references to all the slots, then add a slotchange event listener to the 2nd slot in the template — which is the one that keeps having its contents changed in the example.

Every time the element inserted in the slot changes, we log a report to the console saying which slot has changed, and what the new node inside the slot is.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSlotElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSlotElement)
