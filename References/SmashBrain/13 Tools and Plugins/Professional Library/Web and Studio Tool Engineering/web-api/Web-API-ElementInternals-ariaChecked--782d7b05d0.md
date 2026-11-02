---
title: 'MDN — ElementInternals: ariaChecked property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaChecked
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4be17b8df855b98bdbfae1caf421acca59d1e53fb7d35db2f9ec79d6ae3aec15
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — ElementInternals: ariaChecked property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-checked attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: checkbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaChecked) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariachecked/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariachecked/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaChecked`

## Reference text

The **`ariaChecked`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the [`aria-checked`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) attribute, which indicates the current "checked" state of checkboxes, radio buttons, and other widgets that have a checked state.

> [!NOTE]
> Setting aria attributes on `ElementInternals` allows default semantics to be defined on a custom element. These may be overwritten by author-defined attributes, but ensure that default semantics are retained should the author delete those attributes, or fail to add them at all. For more information see the [Accessibility Object Model explainer](https://wicg.github.io/aom/explainer.html#default-semantics-for-custom-elements-via-the-elementinternals-object).

## Value

A string with one of the following values:

- `"true"`
  - : The element is checked.
- `"mixed"`
  - : Indicates a mixed mode value for a tri-state checkbox or menuitemcheckbox.
- `"false"`
  - : The element supports being checked but is not currently checked.
- `"undefined"`
  - : The element does not support being checked.

## Examples

In this example the value of `ariaChecked` is set to "true".

```js
class CustomControl extends HTMLElement {
  constructor() {
    super();
    this.internals_ = this.attachInternals();
    this.internals_.ariaChecked = "true";
  }
  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaChecked)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaChecked)

## See also

- [ARIA: checkbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
