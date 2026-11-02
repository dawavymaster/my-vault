---
title: 'MDN — ARIA: aria-sort attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-sort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1a2e6f268025ca25e21c246f01955b4bd12544fcca950a51ac7937bbd642109
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 433
---

# MDN — ARIA: aria-sort attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaSort property](../web-api/Web-API-ElementInternals-ariaSort--75eed7775a.md) · [ARIA: aria-pressed attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) · [ARIA: columnheader role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) · [ARIA: rowheader role](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-sort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-sort/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-sort/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-sort`

## Reference text

The `aria-sort` attribute indicates if items in a table or grid are sorted in ascending or descending order.

## Description

If a grid or table provides sort functionality, the `aria-sort` attribute should be set to either `ascending` or `descending` (or `other`) on the header cell element for the sorted column or row.

The `aria-sort` attribute is only set on the currently sorted column or row. Set `aria-sort="ascending"` to indicate the data cells in the column or row are sorted in ascending order. If the sort order is reversed, toggle the value to `aria-sort="descending"`. When a different column or row becomes sorted, the single `aria-sort` attribute is moved to the header cell for the newly sorted column or row with the appropriate value for the sort order.

The `aria-sort` attribute should only be added to a single table or grid header at a time. The attribute is set to inform assistive technology users which column or row is sorted. It doesn't have any impact on the actual sort order.

## Examples

This table loads with the last name column sorted in ascending order.

```html
<table>
  <caption>
    Steering Committee Members
  </caption>
  <thead>
    <tr>
      <th>
        <button>First Name</button>
      </th>
      <th aria-sort="ascending">
        <button>Last Name</button>
      </th>
      <th>
        <button>Company</button>
      </th>
      <th>Email</th>
    </tr>
  </thead>
  <tbody>
    …
  </tbody>
</table>
```

If a user clicks on the _Last Name_ button, [`aria-pressed="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) would be added to the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element and the `aria-sort` value would be toggled to `"descending"` with JavaScript. If the user clicks on a different header button, the `aria-sort` would be removed from the _Last Name_ header to be placed on the clicked button's [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) parent.

We provided instructions in the caption for assistive technology who may not see the down arrows that we would add with CSS targeting the `th[aria-sort="ascending"]` and `th[aria-sort="descending"]` selectors.

## Values

- `ascending`
  - : Items are sorted in ascending order by this column.
- `descending`
  - : Items are sorted in descending order by this column.
- `none` (default)
  - : There is no defined sort applied to the column.
- `other`
  - : A sorting algorithm other than ascending or descending has been applied.

## Associated interfaces

- [Element.ariaSort](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSort)
  - : The [`ariaSort`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSort) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-sort` attribute.
- [ElementInternals.ariaSort](../web-api/Web-API-ElementInternals-ariaSort--75eed7775a.md)
  - : The [`ariaSort`](../web-api/Web-API-ElementInternals-ariaSort--75eed7775a.md) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-sort` attribute.

## Associated roles

Used in roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-sort)

## See also

- [Sortable table example](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table/) - ARIA Authoring Practices Guide (APG)
- [`aria-pressed`](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md)
- The [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) element
