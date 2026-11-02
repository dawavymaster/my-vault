---
title: 'MDN — ARIA: aria-valuemax attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuemax
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5101f0671faa32650b00d761f5d07d93b919b01fdffd20052c0945fa621beb2b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 460
---

# MDN — ARIA: aria-valuemax attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-valuemin attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md) · [ARIA: aria-valuenow attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: meter role](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuemax) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuemax/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuemax/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-valuemax`

## Reference text

The `aria-valuemax` attribute defines the maximum allowed value for a range widget.

## Description

The `aria-valuemax` attribute defines the maximum value allowed for range widgets. It is similar to the `max` attribute of [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md), [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md), and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type [`range`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md), [`number`](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and all the date-time types.

When creating a range type role, including [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md), [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md), [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md), and [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md) on a non-semantic element, the `aria-valuemax` enables defining a maximum that is more than the minimum value and is a required attribute of `slider`, `scrollbar` and `spinbutton`.

Declaring the minimum and maximum values allows assistive technologies to convey the size of the range to users. The minimum value is defined with [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md).

> [!WARNING]
> The [`range`](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md) role itself should **NOT** be used as it is an ["abstract"](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). The `aria-valuemax` attribute is used on all of the range roles subtypes.

## Example

The code below shows a slider with a maximum value of 9.

```html
<div id="dimesLabel">Dimes</div>
<div
  role="slider"
  aria-valuenow="0"
  aria-valuemin="0"
  aria-valuemax="9"
  aria-labelledby="dimesLabel"
  id="dimes"></div>
```

## Values

- `<number>`
  - : An integer or decimal number that is greater than the minimum value.

## Associated interfaces

- [Element.ariaValueMax](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueMax)
  - : The [`ariaValueMax`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueMax) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-valuemax` attribute.
- [ElementInternals.ariaValueMax](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueMax)
  - : The [`ariaValueMax`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueMax) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-valuemax` attribute.

## Associated roles

Used in roles:

- [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)
- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) (required)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md) (required)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md) (required)

Inherited into roles:

- [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md)
- [`progressbar`](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md)
- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuemax)

## See also

- [`range` role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)
- [`<input type="range>` element `max` attribute](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)
- [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md)
- [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md)
