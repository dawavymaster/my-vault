---
title: 'MDN — ARIA: aria-current attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-current
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1cdd62add30b37e86e1e620d1ed25863b236b40f940c555a589c2b1dba3b6aaa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 723
---

# MDN — ARIA: aria-current attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaCurrent property](../web-api/Web-API-Element-ariaCurrent--c66653edf2.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaCurrent property](../web-api/Web-API-ElementInternals-ariaCurrent--02352af672.md) · [ARIA: aria-selected attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) · [ARIA: gridcell role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-current) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-current/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-current/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-current`

## Reference text

A non-null `aria-current` state on an element indicates that this element represents the current item within a container or set of related elements.

## Description

When you have a group of related elements, such as several links in a breadcrumb or steps in a multi-step flow, with one element in the group styled differently from the others to indicate to the sighted user that this is the current element within its group, the `aria-current` should be used to inform the assistive technology user what has been indicated via styling.

In a breadcrumb list, when a link within a set of pagination links is styled to indicate the user is currently on that page, `aria-current="page"` should be set on that link. In a multi step based process with a step indicator such as a multi-page survey or a multi step checkout or registration process, when the current step icon is visually different to represent that it is the current step, that icon's container should have `aria-current="step"` for assistive technology users who may not be able to "see" the visual difference.

The `aria-current` attribute indicates the element on which it is set, to a value other than `false`, represents the current item within a container or set of related elements. Only mark one element in a set of elements as current with `aria-current`.

The `aria-current` attribute accepts a limited list of [values](#values) including `page`, `step`, `location`, `date`, `time`, `true`, and `false`. Any non-null string value not included in this list of enumerated values is treated as if `aria-current="true"` were set, not the default `false` value. If the attribute is not present, is an empty string, is present with no value, or is set to `aria-current="false"` it is not exposed to the user.

When something is selected rather than current, such as a [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) in a [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md), use [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) to indicate the currently-displayed tabpanel.

> [!NOTE]
> Don't use `aria-current` as a substitute for [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) in [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md), [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md) or [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md).

## Example

The breadcrumb for the "current page" should have `aria-current="page"` set on it.

```html
<nav aria-label="Breadcrumb" class="breadcrumb">
  <ol>
    <li>
      <a href="../../../../../">Web technology for developers</a>
    </li>
    <li>
      <a href="../../../../">Accessibility</a>
    </li>
    <li>
      <a href="../../../">ARIA</a>
    </li>
    <li>
      <a href="../../">ARIA States and Properties</a>
    </li>
    <li>
      <a href="./" aria-current="page">ARIA: `aria-current` attribute</a>
    </li>
  </ol>
</nav>
```

If the element representing the current page in the breadcrumb was not a link, the `aria-current` is optional.

## Values

- `page`
  - : Represents the current page within a set of pages such as the link to the current document in a breadcrumb.
- `step`
  - : Represents the current step within a process such as the current step in an enumerated multi step checkout flow.
- `location`
  - : Represents the current location within an environment or context such as the image that is visually highlighted as the current component of a flow chart.
- `date`
  - : Represents the current date within a collection of dates such as the current date within a calendar.
- `time`
  - : Represents the current time within a set of times such as the current time within a timetable.
- `true`
  - : Represents the current item within a set.
- `false` (default)
  - : Does not represent the current item within a set.

## Associated interfaces

- [Element.ariaCurrent](../web-api/Web-API-Element-ariaCurrent--c66653edf2.md)
  - : The [`ariaCurrent`](../web-api/Web-API-Element-ariaCurrent--c66653edf2.md) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-current` attribute.
- [ElementInternals.ariaCurrent](../web-api/Web-API-ElementInternals-ariaCurrent--02352af672.md)
  - : The [`ariaCurrent`](../web-api/Web-API-ElementInternals-ariaCurrent--02352af672.md) property of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the `aria-current` attribute.

## Associated roles

Usable in all roles; except for elements with the role of [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md), [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md) and [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) where [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) should be used

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-current)

## See also

- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)
- [:local-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:local-link)
- [Breadcrumb navigation with `aria-current`](../web-css/Web-CSS-How_to-Layout_cookbook-Breadcrumb_navigation--bc83b3a0d7.md)
