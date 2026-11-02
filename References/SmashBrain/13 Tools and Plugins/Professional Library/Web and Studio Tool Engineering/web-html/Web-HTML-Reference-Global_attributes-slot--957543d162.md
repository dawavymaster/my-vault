---
title: MDN — `slot` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/slot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10a832ebf0257f9847abba8019de935d47cd3af087edc0c3e82b81b622758304
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — `slot` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Components](../web-api/Web-API-Web_components--580fd5e452.md) · [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) · [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md) · [CSS scoping](../web-css/Web-CSS-Guides-Scoping--cc160388a4.md) · [`::slotted()` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--slotted--f44f75f69b.md) · [`<slot>` HTML web component slot element](Web-HTML-Reference-Elements-slot--1bd9bf8307.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/slot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/slot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/slot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.slot`

## Reference text

The **`slot`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) assigns a slot in a [shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) shadow tree to an element: An element with a `slot` attribute is assigned to the slot created by the [slot](Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element whose [`name`](Web-HTML-Reference-Elements-slot--1bd9bf8307.md) attribute's value matches that `slot` attribute's value. You can have multiple elements assigned to the same slot by using the same slot name. Elements without a `slot` attribute are assigned to the unnamed slot, if one exists.

For examples, see our [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md) guide.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/slot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/slot)

## See also

- HTML [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)
- HTML [slot](Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element
- HTML [template](Web-HTML-Reference-Elements-template--d459404402.md) element
- CSS [::slotted](../web-css/Web-CSS-Reference-Selectors--slotted--f44f75f69b.md) pseudo-element
- [CSS scoping](../web-css/Web-CSS-Guides-Scoping--cc160388a4.md) module
- [Web components](../web-api/Web-API-Web_components--580fd5e452.md)
