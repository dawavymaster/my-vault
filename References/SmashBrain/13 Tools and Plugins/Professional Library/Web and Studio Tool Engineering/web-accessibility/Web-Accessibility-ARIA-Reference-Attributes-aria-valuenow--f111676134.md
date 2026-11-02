---
title: 'MDN — ARIA: aria-valuenow attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuenow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3f83c8e6836db87ac6de32fdcbdc6aea06b33012ac838de9d1b4ee005b29e57
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 705
---

# MDN — ARIA: aria-valuenow attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-valuemax attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md) · [ARIA: aria-valuemin attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md) · [ARIA: aria-valuetext attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuenow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuenow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-valuenow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-valuenow`

## Reference text

The `aria-valuenow` attribute defines the current value for a `range` widget.

## Description

The `aria-valuenow` attribute defines the current value for range widgets. It is similar to the `value` attribute of [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md), [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md), and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type [`range`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md), [`number`](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and all the date-time types.

When creating a range type role, including [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md), [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md), [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md), and [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md) on a non-semantic element, the `aria-valuenow` enables defining a current numeric value between the minimum and maximum values. The minimum and maximum values are defined with [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md) and [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md).

> [!WARNING]
> The [`range`](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md) role itself should **NOT** be used as it is an ["abstract"](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md). The `aria-valuenow` attribute is used on all of the range roles subtypes.

```html
<p id="birthyearLabel">What year were you born?</p>
<div
  role="spinbutton"
  tabindex="-1"
  aria-valuenow="1984"
  aria-valuemin="1900"
  aria-valuemax="2021"
  aria-labelledby="birthyearLabel">
  <span class="value"> 1984 </span>
  <span role="button">
    <span aria-hidden="true">+</span>
    Increment year by 1
  </span>
  <span role="button">
    <span aria-hidden="true">-</span>
    Decrement year by 1
  </span>
</div>
```

Use semantic HTML elements when you can:

```html
<label for="birthyear">What year were you born?</label>
<input type="number" id="birthyear" value="1984" min="1900" max="2021" />
```

If there is no known value, like when a progress bar is in an indeterminate state, don't set an `aria-valuenow` attribute.

When there is no `aria-valuenow` set, no information is implied about a current value.

When used with sliders and spinbuttons, assistive technologies announce the actual value to users.

When used with progressbar and scrollbar, assistive technologies announce the value to users as a percent. When `aria-valuemin` and `aria-valuemax` are both defined, the percent value is calculated as a position on the range. Otherwise, the actual value is announced as a percent.

When the value to be announced, either the actual value or the value as a percent, may not be clear to users, the [`aria-valuetext`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md) attribute should be used to provide a user-friendly representation of the value. When set, the valuetext string is announced instead of the valuenow numeric value. For example, if a slider represents the days of the week, so the day of the week's `aria-valuenow` is a number, the `aria-valuetext` property should be set to a string that makes the slider value understandable, such as "Monday".

## Examples

```html
<p id="temperatureLabel">Oven Temperature</p>
<div
  role="meter"
  id="temperature"
  aria-valuenow="205"
  aria-valuemin="70"
  aria-valuemax="250"
  aria-labelledby="temperatureLabel">
  <div class="meter-color" aria-hidden="true"></div>
</div>
```

The first rule of ARIA use is "if you can use a native feature with the semantics and behavior you require already built in, instead of repurposing an element and **adding** an ARIA role, state or property to make it accessible, then do so."

```html
<label for="temperature">Oven Temperature</label>
<input type="range" id="temperature" value="205" min="70" max="250" step="5" />
```

If we employ native HTML semantics with [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) we get styles and semantics for free.

## Values

- `<number>`
  - : A decimal number, between the minimum and maximum values.

## Associated interfaces

- [Element.ariaValueNow](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueNow)
  - : The [`ariaValueNow`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaValueNow) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-valuenow` attribute.
- [ElementInternals.ariaValueNow](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueNow)
  - : The [`ariaValueNow`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaValueNow) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-valuenow` attribute.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-valuenow)

## See also

- [`range` role](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md)
- [`<input type="range>` element `value` attribute](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)
- [`aria-valuetext`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md)
- [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md)
- [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md).
