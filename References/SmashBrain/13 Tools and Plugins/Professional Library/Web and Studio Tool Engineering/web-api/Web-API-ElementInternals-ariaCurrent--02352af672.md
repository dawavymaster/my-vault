---
title: 'MDN — ElementInternals: ariaCurrent property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaCurrent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45b125f174546b1417b1ca257c9e5a0bf95a93bff898ca0caa338dfeb37d2573
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — ElementInternals: ariaCurrent property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-current attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaCurrent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariacurrent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariacurrent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaCurrent`

## Reference text

The **`ariaCurrent`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the [`aria-current`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md) attribute, which indicates the element that represents the current item within a container or set of related elements.

> [!NOTE]
> Setting aria attributes on `ElementInternals` allows default semantics to be defined on a custom element. These may be overwritten by author-defined attributes, but ensure that default semantics are retained should the author delete those attributes, or fail to add them at all. For more information see the [Accessibility Object Model explainer](https://wicg.github.io/aom/explainer.html#default-semantics-for-custom-elements-via-the-elementinternals-object).

## Value

A string with one of the following values:

- `"page"`
  - : Represents the current page within a set of pages.
- `"step"`
  - : Represents the current step within a process.
- `"location"`
  - : Represents the current location, for example the current page in a breadcrumbs hierarchy.
- `"date"`
  - : Represents the current date within a collection of dates.
- `"time"`
  - : Represents the current time within a set of times.
- `"true"`
  - : Represents the current item within a set.
- `"false"`
  - : Does not represent the current item within a set.

## Examples

In this example the value of `ariaCurrent` is set to "page".

```js
class CustomControl extends HTMLElement {
  constructor() {
    super();
    this.internals_ = this.attachInternals();
    this.internals_.ariaCurrent = "page";
  }
  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaCurrent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaCurrent)

## See also

- [Using the aria-current attribute](https://tink.uk/using-the-aria-current-attribute/)
