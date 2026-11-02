---
title: 'MDN — Element: role property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 114b206c21f9054b52a8d968cfcf74cecb0ffe05fd49a8ad376b4cb760079a2a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — Element: role property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [ARIA states and properties (attributes)](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [ARIA: list role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.role`

## Reference text

The **`role`** property of the [Element](Web-API-Element--269bf6482f.md) interface returns the explicitly set [WAI-ARIA role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) for the element.

All HTML elements have an implicit ARIA role, even if that role is [`generic`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md). This semantic association allows tools to present and support interaction with the object in a manner that is consistent with user expectations about other objects of that type. The `role` attribute is used to explicitly set the element's ARIA role, overriding the implicit role. For example, a [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), which has an implicit [`list`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) role, might have [`role="treegrid"`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md) explicitly set. The `role` property reflects the explicitly set value of the `role` attribute—in this case `treegrid`; it does not return the element's implicit `list` role unless explicitly set.

The full list of defined ARIA roles can be found on the [ARIA roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) reference page.

## Value

A string; the value of the `role` attribute or `null` if not explicitly set.

## Examples

In this example, images with empty or missing `alt` attributes are given a `role` of [`presentation`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md):

```js
const images = document.querySelectorAll("img");
images.forEach((image) => {
  if (!image.alt) {
    image.role = "presentation";
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/role)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/role)

## See also

- [ElementInternals.role](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/role)
- [ARIA attributes](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md)
