---
title: 'MDN — Element: assignedSlot property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/assignedSlot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 484b7d50b9cd7dc617c291b785ad388157e2142a1f9191da85f6157cedb0988c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — Element: assignedSlot property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md) · [ShadowRoot: mode property](Web-API-ShadowRoot-mode--2d105d6d07.md) · [`<slot>` HTML web component slot element](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) · [`<span>` HTML content span element](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/assignedSlot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/assignedslot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/assignedslot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.assignedSlot`

## Reference text

The **`assignedSlot`** read-only
property of the [Element](Web-API-Element--269bf6482f.md) interface returns an
[HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md) representing the [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element the
node is inserted in.

## Value

An [HTMLSlotElement](Web-API-HTMLSlotElement--1cfefa2487.md) instance, or `null` if the element is not
assigned to a slot, or if the associated shadow root was attached with its
[mode](Web-API-ShadowRoot-mode--2d105d6d07.md) set to `closed` (see
[Element.attachShadow](Web-API-Element-attachShadow--bf9aad782b.md) for further details).

## Examples

In our [simple-template example](https://github.com/mdn/web-components-examples/tree/main/simple-template) ([see it live](https://mdn.github.io/web-components-examples/simple-template/)), we create a trivial custom element example called
`<my-paragraph>` in which a shadow root is attached and then populated
using the contents of a template that contains a slot named `my-text`.

When `<my-paragraph>` is used in the document, the slot is populated
by a slottable element by including it inside the element with a
[`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) attribute
with the value `my-text`. Here is one such example:

```html
<my-paragraph>
  <span slot="my-text">Let's have some different text!</span>
</my-paragraph>
```

In our JavaScript file we get a reference to the [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) shown above,
then log a reference to the original `<slot>` element the
`<span>` was inserted in.

```js
let slottedSpan = document.querySelector("my-paragraph span");
console.log(slottedSpan.assignedSlot); // logs '<slot name="my-text">'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/assignedSlot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/assignedSlot)
