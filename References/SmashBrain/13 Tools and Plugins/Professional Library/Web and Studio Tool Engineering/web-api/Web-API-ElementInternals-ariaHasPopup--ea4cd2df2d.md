---
title: 'MDN — ElementInternals: ariaHasPopup property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaHasPopup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a17440e55661c2cc7826196ae056a12ce5cf4b8f5989d985ee48b4385fd49fe7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — ElementInternals: ariaHasPopup property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-haspopup attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaHasPopup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariahaspopup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariahaspopup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaHasPopup`

## Reference text

The **`ariaHasPopup`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the [`aria-haspopup`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) attribute, which indicates the availability and type of interactive popup element, such as menu or dialog, that can be triggered by an element.

> [!NOTE]
> Setting aria attributes on `ElementInternals` allows default semantics to be defined on a custom element. These may be overwritten by author-defined attributes, but ensure that default semantics are retained should the author delete those attributes, or fail to add them at all. For more information see the [Accessibility Object Model explainer](https://wicg.github.io/aom/explainer.html#default-semantics-for-custom-elements-via-the-elementinternals-object).

## Value

A string with one of the following values:

- `"false"`
  - : The element does not have a popup.
- `"true"`
  - : The element has a popup that is a menu.
- `"menu"`
  - : The element has a popup that is a menu.
- `"listbox"`
  - : The element has a popup that is a listbox.
- `"tree"`
  - : The element has a popup that is a tree.
- `"grid"`
  - : The element has a popup that is a grid.
- `"dialog"`
  - : The element has a popup that is a dialog.

## Examples

In this example the value of `ariaHasPopup` is set to "true".

```js
class CustomControl extends HTMLElement {
  constructor() {
    super();
    this.internals_ = this.attachInternals();
    this.internals_.ariaHasPopup = "true";
  }
  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaHasPopup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaHasPopup)
