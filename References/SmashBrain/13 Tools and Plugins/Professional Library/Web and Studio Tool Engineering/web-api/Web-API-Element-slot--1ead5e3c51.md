---
title: 'MDN — Element: slot property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/slot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 374553372713473e466f08e5061b8845ef39346c5686ab4de5e1f564868165e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — Element: slot property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Web Components](Web-API-Web_components--580fd5e452.md) · [Using templates and slots](Web-API-Web_components-Using_templates_and_slots--35b78cee69.md) · [`<span>` HTML content span element](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) · [`slot` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/slot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/slot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/slot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.slot`

## Reference text

The **`slot`** property of the [Element](Web-API-Element--269bf6482f.md) interface returns the name of the shadow DOM slot the element is inserted in. It reflects the element's [`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) content attribute.

A slot is a placeholder inside a [web component](Web-API-Web_components--580fd5e452.md) that users can fill with their own markup (see [Using templates and slots](Web-API-Web_components-Using_templates_and_slots--35b78cee69.md) for more information).

## Value

A string.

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
then log a reference to the name of the corresponding `<slot>` element.

```js
let slottedSpan = document.querySelector("my-paragraph span");
console.log(slottedSpan.slot); // logs 'my-text'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/slot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/slot)
