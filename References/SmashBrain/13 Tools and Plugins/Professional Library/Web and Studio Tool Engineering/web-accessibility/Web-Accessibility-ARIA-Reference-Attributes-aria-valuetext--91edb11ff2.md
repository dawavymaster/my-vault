---
title: 'MDN — ARIA: aria-valuetext attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuetext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 718e2716d84301dece988944bfb34cb13fc25d38c3375d59d38f2b631baa9201
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 414
---

# MDN — ARIA: aria-valuetext attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-valuenow attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md) · [ARIA: meter role](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md) · [ARIA: progressbar role](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md) · [ARIA: range role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuetext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuetext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuetext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-valuetext`

## Reference text

The `aria-valuetext` attribute defines the human-readable text alternative of `aria-valuenow` for a range widget.

## Description

Numbers — even percentages — aren't always user-friendly. Assistive technologies present [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md) as numeric values. If a progress bar is at 8%, what does that mean? `aria-valuetext` provides a way of presenting the current value in a more user-friendly, human-understandable way. For example, a battery meter value might be conveyed as `aria-valuetext="8% (34 minutes) remaining"`.

The `aria-valuetext` attribute is used with the `aria-valuenow` attribute, not instead of it, unless that value is not known.

`aria-valuetext` is only needed when the numeric value of `aria-valuenow` is not meaningful. For example, a range's values are numeric but may be used for non-numeric values, such as college class level. The values of `aria-valuenow` for a 4-year college could range from 1 through 4, which indicate the position of each value in the value space. In this case, the `aria-valuetext` could be one of the strings: "first year", "sophomore", "junior", and "senior".

If the numeric value is meaningful, such as a spinner with `aria-valuenow="3"` for how many pizza slices you want to order, `aria-valuetext` is not needed.

When both the `aria-valuetext` and `aria-valuenow` are included, the `aria-valuetext` is announced. When there is no `aria-valuetext` attribute, assistive technologies will announce the `aria-valuenow` attribute for the current value.

## Values

- `<string>`
  - : A human-readable text alternative of the `aria-valuenow` value.

## Associated interfaces

- [Element.ariaValueText](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueText)
  - : The [`ariaValueText`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueText) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-valuetext` attribute.
- [ElementInternals.ariaValueText](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueText)
  - : The [`ariaValueText`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueText) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-valuetext` attribute.

## Associated roles

Used in roles:

- [`range`](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)

Inherited into roles:

- [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)
- [`progressbar`](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md)
- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuetext)

## See also

- [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md)
