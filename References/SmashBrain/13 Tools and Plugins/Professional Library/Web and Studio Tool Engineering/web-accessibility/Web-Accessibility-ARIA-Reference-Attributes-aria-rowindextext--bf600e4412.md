---
title: 'MDN — ARIA: aria-rowindextext attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-rowindextext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11e885cf5f21557489efd609638cc7c2d584616b3fabab5b217c19e8758a02a2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — ARIA: aria-rowindextext attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-colindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) · [ARIA: aria-colindextext attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindextext--9992781240.md) · [ARIA: aria-rowcount attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) · [ARIA: aria-rowindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-rowindextext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-rowindextext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-rowindextext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-rowindextext`

## Reference text

The `aria-rowindextext` attribute defines a human-readable text alternative of `aria-rowindex`.

## Description

When you have a very long table or when you purposefully want to display just a section of a table, not all rows may be present in the DOM. When this happens, we use the [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md) with an integer value to define how many rows the table (or grid) would have if all the rows were present and add the [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md) property on each row and spanning cell to provide information on the row index within that larger table. When the value of `aria-rowindex` is not meaningful or does not reflect the displayed index, we can also add the `aria-rowindextext` to provide a human-readable text alternative to the `aria-rowindex` integer value.

The `aria-rowindextext` should only be included **in addition to**, not as a replacement of, the `aria-rowindex`. Some assistive technologies use the numeric row index for the purpose of keeping track of the user's position or providing alternative table navigation. The `aria-rowindextext` is useful if that integer value isn't meaningful or does not reflect the displayed index, such as a game of Chess or Battleship.

The `aria-rowindextext` is added to each [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) or to elements with the `row` role. It can also be addition to cells or owned elements of each row.

## Values

- `<string>`
  - The human-readable text alternative of the numeric [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md)

## Associated interfaces

- [Element.ariaRowIndexText](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowIndexText)
  - : The [`ariaRowIndexText`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRowIndexText) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-rowindextext` attribute.
- [ElementInternals.ariaRowIndexText](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowIndexText)
  - : The [`ariaRowIndexText`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaRowIndexText) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-rowindextext` attribute.

## Associated roles

Used in roles:

- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)

Inherited into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-rowindextext)

## See also

- [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md)
- [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md)
- [`aria-rowspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md)
- [`aria-colindextext`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindextext--9992781240.md)
- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md)
