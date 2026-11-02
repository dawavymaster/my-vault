---
title: 'MDN — ARIA: aria-braillelabel attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-braillelabel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b117f01ffd644da567f7454acb6a50ab25798343aa4ff77324780bc23309cd9f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — ARIA: aria-braillelabel attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: ariaBrailleLabel property](../web-api/Web-API-Element-ariaBrailleLabel--0f8a95a6e2.md) · [ARIA: aria-brailleroledescription attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-braillelabel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-braillelabel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-braillelabel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-braillelabel`

## Reference text

The global `aria-braillelabel` property defines a string value that labels the current element, which is intended to be converted into Braille.

## Description

The global `aria-braillelabel` attribute is similar to the global [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) in that it defines a string value that labels the current element. While `aria-label` is read by the screen reader, the contents of the `aria-braillelabel` attribute are converted into Braille; providing the user with a recognizable name of the object in braille.

The purpose of the `aria-braillelabel` property is to override how assistive technologies localize and express the accessible name of an element in Braille. It should only be used when, without this attribute, the accessible name would not be the desired user experience when converted to braille.

When using `aria-braillelabel`, ensure that:

- The element to which `aria-braillelabel` is applied has a valid accessible name.
- The value of `aria-braillelabel` has actual content and is not empty or only whitespace in unicode or unicode braille.
- The value is NOT the same as the accessible name.
- The `aria-braillelabel` values are localized to align with the document language.
- Communicate to the user that this attribute is available, especially if the content contains unicode braille patterns, so the user knows to set the settings to apply user specific braille translations

> [!NOTE]
> Assistive technologies with braille support can convert the accessible names to braille.
> Therefore, only use `aria-braillelabel` when the accessible name is not the user experience you want.

Using only the accessible name, e.g., from content or via `aria-label` is almost always the better user experience, so don't use aria-braillelabel to replicate aria-label. Only use `aria-braillelabel` if the accessible name cannot provide an adequate braille representation.

```html
<button aria-braillelabel="***">
  <img alt="3 out of 5 stars" src="three_stars.png" />
</button>
```

A braille display may display "btn \*\*\*" in Braille rather than the more verbose "btn gra 3 out of 5 stars".

## Values

- `<string>`
  - : The value is a string, an unconstrained value type, that is intended to be converted into braille.

## Associated roles

Used in **ALL** roles.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-braillelabel)

## See also

- [Element.ariaBrailleLabel](../web-api/Web-API-Element-ariaBrailleLabel--0f8a95a6e2.md)
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
- [`aria-brailleroledescription`](Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md)
