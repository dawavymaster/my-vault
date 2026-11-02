---
title: 'MDN — ARIA: meter role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/meter_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25933e5355fc74ba81424569f9b4e04c65041b9c6d037e10b024f8b5a856ca41
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 508
---

# MDN — ARIA: meter role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-valuemax attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md) · [ARIA: aria-valuemin attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md) · [ARIA: aria-valuenow attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/meter_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/meter_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/meter_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#meter`

## Reference text

The `meter` role is used to identify an element being used as a meter.

> [!NOTE]
> Where possible, it is recommended that you use a native [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element rather than the `meter` role, as native elements are more widely supported by user agents and assistive technology.

## Description

A meter is a graphical display of a numeric value within a defined range. For example, showing battery percentage. A meter is not appropriate for values that do not have a meaningful maximum limit. Meters should not be used to indicate progress (for example loading), this should be communicated with the [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) element.

Each element with `role="meter"` must also have one of the following:

- An [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) attribute.
- An [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute pointing to an element with text that describes the meter.

### All descendants are presentational

There are some types of user interface components that, when represented in a platform accessibility API, can only contain text. Accessibility APIs do not have a way of representing semantic elements contained in a `meter`. To deal with this limitation, browsers automatically apply role [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) to all descendant elements of any `meter` element as it is a role that does not support semantic children.

For example, consider the following `meter` element, which contains a heading.

```html
<div role="meter"><h3>Title of my meter</h3></div>
```

Because descendants of `meter` are presentational, the following code is equivalent:

```html
<div role="meter"><h3 role="presentation">Title of my meter</h3></div>
```

From the assistive technology user's perspective, the heading does not exist since the previous code snippets are equivalent to the following in the [accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md).:

```html
<div role="meter">Title of my meter</div>
```

### Associated ARIA roles, states, and properties

- [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md)
  - : Set to a decimal value between `aria-valuemin` and `aria-valuemax` indicating the current value of the meter.
- [`aria-valuetext`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md)
  - : Assistive technologies often present the value of `aria-valuenow` as a percentage. If this would not be accurate use this property to make the meter value understandable.
- [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md)
  - : Set to a decimal value representing the minimum value, and less than `aria-valuemax`.
- [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md)
  - : Set to a decimal value representing the maximum value, and greater than `aria-valuemin`.

It is recommended to use a native [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element rather than the `meter` role. User agents provide a stylize widget for the [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element based on the current `value` as it relates to the `min` and `max` values. When using non-semantic elements, all features of the native semantic element need to be recreated with ARIA attributes, JavaScript and CSS.

## Examples

An example of a meter using `role="meter"`:

```html
<div
  role="meter"
  aria-valuenow="90"
  aria-valuemin="0"
  aria-valuemax="100"
  aria-labelledby="cpu_usage_label">
  <svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="width: 90%">
    <rect x="0" y="0" width="100%" height="100%" fill="currentColor"></rect>
  </svg>
</div>
```

In the above scenario, when the `aria-valuenow` value updates, the width of the SVG also needs to be updated as can be seen in [the ARIA Authoring Practices Guide (APG) working meter example](https://www.w3.org/WAI/ARIA/apg/patterns/meter/examples/meter/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/meter_role)

## See also

- [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md)
- [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md)
