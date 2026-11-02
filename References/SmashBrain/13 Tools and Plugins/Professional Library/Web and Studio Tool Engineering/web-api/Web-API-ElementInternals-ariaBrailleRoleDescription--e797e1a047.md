---
title: 'MDN — ElementInternals: ariaBrailleRoleDescription property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleRoleDescription
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba8da54776532d3c86656fb4e1aad9eab604eefbacf78eac456a0625c937b5aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — ElementInternals: ariaBrailleRoleDescription property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-brailleroledescription attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) · [ARIA: aria-roledescription attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md) · [WAI-ARIA Roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleRoleDescription) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariabrailleroledescription/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/ariabrailleroledescription/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ElementInternals.ariaBrailleRoleDescription`

## Reference text

The **`ariaBrailleRoleDescription`** property of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the [`aria-brailleroledescription`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) attribute, which defines the ARIA braille role description of the element.

This property may be used to provide an abbreviated version of the [`aria-roledescription`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md) value.
It should only be used if `aria-roledescription` is present and in the rare case where it is too verbose for braille.
The [`aria-brailleroledescription`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-brailleroledescr--ff7081015d.md) contains additional information about when the property should be set.

## Value

A string that is intended to be converted into braille.

## Examples

Assuming we have a custom slide element:

```js
class CustomSlide extends HTMLElement {
  constructor() {
    super();
    this._internals = this.attachInternals();
    this._internals.role = "slide";
  }

  // …
}

customElements.define("custom-slide", CustomSlide);
```

We can retrieve and set the value of the custom element's `aria-brailleroledescription` value:

```js
const customEl = document.querySelector("custom-slide");
log(customEl.ariaBrailleRoleDescription);
customEl.ariaBrailleRoleDescription = "sd";
log(customEl.ariaBrailleRoleDescription);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleRoleDescription)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleRoleDescription)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaBrailleRoleDescription)

### See also

- [ARIA roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)
