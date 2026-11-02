---
title: 'MDN — ElementInternals: ariaSort property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 410aa4b40b9f96fb87159832f943c365eb0718ff9653cf9dabc99247f673eb2c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — ElementInternals: ariaSort property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-sort attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) · [ARIA: table role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariasort/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariasort/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaSort`

## Reference text

The **`ariaSort`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the [`aria-sort`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md) attribute, which indicates if items in a table or grid are sorted in ascending or descending order.

> [!NOTE]
> Setting aria attributes on `ElementInternals` allows default semantics to be defined on a custom element. These may be overwritten by author-defined attributes, but ensure that default semantics are retained should the author delete those attributes, or fail to add them at all. For more information see the [Accessibility Object Model explainer](https://wicg.github.io/aom/explainer.html#default-semantics-for-custom-elements-via-the-elementinternals-object).

## Value

A string with one of the following values:

- `"ascending"`
  - : Items are sorted in ascending order by this column.
- `"descending"`
  - : Items are sorted in descending order by this column.
- `"none"`
  - : There is no defined sort applied to the column.
- `"other"`
  - : A sort algorithm other than ascending or descending has been applied.

## Examples

In this example the value of `ariaSort` is set to "ascending".

```js
class CustomControl extends HTMLElement {
  constructor() {
    super();
    this.internals_ = this.attachInternals();
    this.internals_.ariaSort = "ascending";
  }
  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSort)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSort)

## See also

- [ARIA: table role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
