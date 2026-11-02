---
title: 'MDN — ARIA: aria-hidden attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-hidden
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 30330674d6ed5d43704903f3a5975fff9a8f1107ef880046a612dbdb4bbf4b54
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 741
---

# MDN — ARIA: aria-hidden attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaHidden property](../web-api/Web-API-ElementInternals-ariaHidden--11f6afcdc0.md) · [ARIA: aria-disabled attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) · [ARIA: aria-expanded attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [ARIA: aria-modal attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-hidden) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-hidden/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-hidden/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-hidden`

## Reference text

The `aria-hidden` state indicates whether the element is exposed to an accessibility API.

## Description

The `aria-hidden` attribute can be used to hide non-interactive content from the accessibility API.

Adding `aria-hidden="true"` to an element removes that element and all of its children from the accessibility tree. This can improve the experience for assistive technology users by hiding:

- Purely decorative content, such as icons or images
- Duplicated content, such as repeated text
- Offscreen or collapsed content, such as menus

The presence of the `aria-hidden` attribute hides content from assistive technology but doesn't visually hide anything.

`aria-hidden="true"` should not be used on elements that can receive focus. Additionally, since this attribute is inherited by an element's children, it should not be added onto the parent or ancestor of a focusable element.

> [!WARNING]
> Do not use `aria-hidden="true"` on focusable elements.

An element's hidden status is based on whether it is rendered. Rendering is usually controlled by CSS. For example, an element whose `display` property is set to `none` via CSS is not rendered. An element is considered hidden if it, or any of its ancestors are not rendered or have their `aria-hidden` attribute value set to true. Note that an element and its children that has `aria-hidden="true"` declared on it will still be visible, unless also hidden by CSS.

Use caution when using `aria-hidden` to hide visibly rendered content from assistive technologies. You should not be hiding visible content unless doing so improves the experience for users of assistive technologies by removing redundant or extraneous content. Only when identical or equivalent meaning and functionality is exposed to assistive technologies can removing visible content from the accessibility API be considered.

> [!NOTE]
> Consider all disabilities when hiding visibly rendered content from assistive technologies. Not all users of assistive technology are visually impaired. If visible content doesn't match text content in the accessibility API, the user experience will be negatively impacted for sighted users.

On the surface, the `aria-hidden="true"` and the `role="presentation"` and its synonym `role="none"` seem similar, but the intent behind each is different.

- `aria-hidden="true"` will remove the entire element from the accessibility API.
- `role="presentation"` and `role="none"` will remove the semantic meaning of an element while still exposing it and its content to assistive technology.

`aria-hidden="true"` should not be added when:

- The HTML [`hidden`](../web-html/Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md) attribute is present
- The element or the element's ancestor is hidden with [`display: none`](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md)
- The element or the element's ancestor is hidden with [`visibility: hidden`](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md)

In all three scenarios, the attribute is unnecessary to add because the element has already been removed from the accessibility tree. Visually hiding elements with `display` or `visibility` hides content from the screen and from assistive technologies.

Using `aria-hidden="false"` will not re-expose the element to assistive technology if any of its parents specify `aria-hidden="true"`.

## Example

Adding `aria-hidden="true"` to the icon hides the icon character from being included in the accessible name.

```html
<button>
  <span class="fa fa-tweet" aria-hidden="true"></span>
  <span class="label"> Tweet </span>
</button>
```

We have a button with [a Font Awesome icon](https://fontawesome.com/). We hide the icon from assistive technologies with `aria-hidden="true"`, as exposing the icon to assistive technologies could lead to redundancy or, if the icon doesn't have the same content as the visible text, confusion.

## Values

- `false`
  - : The element is exposed to the accessibility API as if it was rendered.
- `true`
  - : The element is hidden from the accessibility API.
- `undefined` (default)
  - : The element's hidden state is determined by the user agent based on whether it is rendered.

## Associated interfaces

- [Element.ariaHidden](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaHidden)
  - : The [`ariaHidden`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaHidden) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-hidden` attribute, which Indicates whether the element is exposed to an accessibility API.
- [ElementInternals.ariaHidden](../web-api/Web-API-ElementInternals-ariaHidden--11f6afcdc0.md)
  - : The [`ariaHidden`](../web-api/Web-API-ElementInternals-ariaHidden--11f6afcdc0.md) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-hidden` attribute

## Associated roles

Used in **ALL** roles

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-hidden)

## See also

- [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md)
- [`aria-modal`](Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md)
- [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md)
- HTML [`hidden`](../web-html/Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md) attribute
- CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property
- CSS [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) property
