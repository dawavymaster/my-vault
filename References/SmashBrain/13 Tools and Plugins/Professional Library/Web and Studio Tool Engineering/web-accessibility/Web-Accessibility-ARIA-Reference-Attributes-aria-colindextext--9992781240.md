---
title: 'MDN — ARIA: aria-colindextext attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colindextext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f9116fc9c5d7d18e57d00c3002735a3dfba2e42fbb2c60913e6494774b57c27
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 581
---

# MDN — ARIA: aria-colindextext attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-colcount attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) · [ARIA: aria-colindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) · [ARIA: aria-rowindextext attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindextext--bf600e4412.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colindextext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-colindextext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-colindextext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-colindextext`

## Reference text

The `aria-colindextext` attribute defines a human-readable text alternative of the numeric [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md).

## Description

When you have a very large table or when you purposefully want to display just a section of a table, not all columns may be present in the DOM. When this happens, we use the [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md) with an integer value to define how many columns the table (or grid) would have if all the columns were present and add the [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) property on each column to provide information on the column index within that larger table.

In the following HTML snippet, our table has 8 columns, but we are only displaying 4. The "city" column is the fifth column of our larger table, as defined by `aria-colindex="5"`.

```html
<table aria-colcount="8">
  <thead>
    <tr>
      <th aria-colindex="1" scope="col">First name</th>
      <th aria-colindex="2" scope="col">Last name</th>
      <th aria-colindex="5" scope="col">City</th>
      <th aria-colindex="7" scope="col">Zip</th>
    </tr>
  </thead>
  …
</table>
```

This table is not very complex. Had this been a 100+ column spreadsheet or a grid without column headers, such as a chess board, the provided or calculated value of `aria-colindex` might not be meaningful or may not reflect the displayed index. When this is the case, `aria-colindextext` can be included. The value is a string that is a human-readable text alternative to the numeric `aria-colindex`.

```html
<table aria-colcount="128">
  <thead>
    <tr>
      <th aria-colindex="1" aria-colindextext="NYSE stock symbol" scope="col">
        NYSE
      </th>
      <th
        aria-colindex="110"
        aria-colindextext="Value at start of 2021"
        scope="col">
        01/21
      </th>
      <th
        aria-colindex="122"
        aria-colindextext="Value at start of 2022"
        scope="col">
        01/22
      </th>
      <th aria-colindex="124" scope="col">Recommendation</th>
    </tr>
  </thead>
  …
</table>
```

In the above example, the table has 128 columns of which only 4 columns are shown. The `aria-colindextext` is used in three columns to provide human-readable text alternatives. By including `aria-colindextext="Value at start of 2021"`, assistive technologies can announce "Value at start of 2021" instead of "Column 110".

Only use `aria-colindextext` when the provided or calculated value of `aria-colindex` is not meaningful or does not reflect the displayed index. Whenever you include `aria-colindextext`, also keep the `aria-colindex` as some assistive technologies rely on the numeric column index for the purpose of keeping track of the user's position and in providing alternative table navigation.

> [!NOTE]
> While `aria-colindex` can be added to a row when all the columns present are contiguous as sequential values can be deduced, `aria-colindextext` is NOT a supported property of [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md).

See related [`aria-rowindextext`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindextext--bf600e4412.md).

## Values

- `<string>`
  - : The human-readable text alternative of the numeric [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md)

## Associated interfaces

- [Element.ariaColIndexText](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColIndexText)
  - : The [`ariaColIndexText`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColIndexText) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-colindextext` attribute.
- [ElementInternals.ariaColIndexText](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColIndexText)
  - : The [`ariaColIndexText`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaColIndexText) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-colindextext` attribute.

## Associated roles

Used in roles:

- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)

Inherits into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colindextext)

## See also

- [`Element.ariaColIndexText`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColIndexText)
- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md)
- [`aria-rowindextext`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindextext--bf600e4412.md)
- [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md)
- [`cell` role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
- [`columnheader` role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader` role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
