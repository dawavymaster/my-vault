---
title: 'MDN — ARIA: aria-valuemin attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuemin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37863036d02da3deb7ad6732f089e76b8d12ef0a1a7f929d430371245adb0bac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 439
---

# MDN — ARIA: aria-valuemin attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-valuemax attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md) · [ARIA: aria-valuenow attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: meter role](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuemin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuemin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuemin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-valuemin`

## Reference text

The `aria-valuemin` attribute defines the minimum allowed value for a range widget.

## Description

The `aria-valuemin` attribute defines the minimum value allowed for range widgets. It is similar to the `min` attribute of [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md), [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md), and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type [`range`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md), [`number`](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and all the date-time types.

When creating a range type role, including [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md), [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md), [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md), and [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md) on a non-semantic element, the `aria-valuemin` enables defining a minimum that is less than the maximum value and is a required attribute of `slider`, `scrollbar` and `spinbutton`.

Declaring the minimum and maximum values allows assistive technologies to convey the size of the range to users.

The maximum value is defined with [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md).

> [!WARNING]
> The [`range`](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md) role itself should **NOT** be used as it is an ["abstract"](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). The `aria-valuemin` attribute is used on all of the range roles subtypes.

## Values

- `<number>`
  - : A decimal number, below the maximum value.

## Associated interfaces

- [Element.ariaValueMin](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueMin)
  - : The [`ariaValueMin`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueMin) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-valuemin` attribute.
- [ElementInternals.ariaValueMin](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueMin)
  - : The [`ariaValueMin`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueMin) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-valuemin` attribute.

## Associated roles

Used in roles:

- [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)
- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)

Inherited into roles:

- [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)
- [`progressbar`](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md)
- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuemin)

## See also

- [`range` role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)
- [`<input type="range>` element `min` attribute](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)
- [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md)
- [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md)
