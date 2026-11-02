---
title: 'MDN — ElementInternals: ariaAtomic property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaAtomic
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ac2e94dbc86b3ab4eae9b1d4d037af0a2dfaa8623dc60d923d9a22c4b5d9c03
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — ElementInternals: ariaAtomic property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-atomic attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaAtomic) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariaatomic/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariaatomic/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaAtomic`

## Reference text

The **`ariaAtomic`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the [`aria-atomic`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) attribute, which indicates whether assistive technologies will present all, or only parts of, the changed region based on the change notifications defined by the `aria-relevant` attribute.

> [!NOTE]
> Setting aria attributes on `ElementInternals` allows default semantics to be defined on a custom element. These may be overwritten by author-defined attributes, but ensure that default semantics are retained should the author delete those attributes, or fail to add them at all. For more information see the [Accessibility Object Model explainer](https://wicg.github.io/aom/explainer.html#default-semantics-for-custom-elements-via-the-elementinternals-object).

## Value

A string with one of the following values:

- `"false"`
  - : Assistive technologies will present only the changed node or nodes.
- `"true"`
  - : Assistive technologies will present the entire changed region as a whole, including the author-defined label if one exists.

## Examples

In this example the value of `ariaAtomic` is set to "true" in the constructor for a custom element.

```js
class MyCustomElement extends HTMLElement {
  constructor() {
    super();
    this.internals_ = this.attachInternals();
    this.internals_.ariaAtomic = "true";
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaAtomic)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaAtomic)
