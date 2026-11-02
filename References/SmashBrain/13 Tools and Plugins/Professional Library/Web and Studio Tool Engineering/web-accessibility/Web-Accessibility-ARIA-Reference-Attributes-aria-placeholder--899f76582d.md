---
title: 'MDN — ARIA: aria-placeholder attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-placeholder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33847db07f443fedfbddd59ebdfaf68114c7cb2215698599e5ce86ced6cd90db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 502
---

# MDN — ARIA: aria-placeholder attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: searchbox role](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md) · [ARIA: textbox role](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-placeholder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-placeholder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-placeholder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-placeholder`

## Reference text

The `aria-placeholder` attribute defines a short hint (a word or short phrase) intended to help the user with data entry when a form control has no value. The hint can be a sample value or a brief description of the expected format.

## Description

A placeholder is text that appears in the form control when it has no value set. The HTML [`placeholder`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute enables providing a sample value or a brief description of the expected format for several HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) types and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).

If you are creating a `textbox` using any other element, `placeholder` is not supported. That is where `aria-placeholder` comes into play. The `aria-placeholder` attribute can be used to defines a short hint to help the user understand what type of data is expected when a non-semantic form control has no value.

```html
<span id="date-of-birth">Birthday</span>
<div
  contenteditable
  role="textbox"
  aria-labelledby="date-of-birth"
  aria-placeholder="MM-DD-YYYY">
  MM-DD-YYYY
</div>
```

The placeholder hint should be shown to the user whenever the control's value is empty, including when a value is deleted.

> [!NOTE]
> ARIA only modifies the accessibility tree for an element and therefore how assistive technology presents the content to your users. ARIA doesn't change anything about an element's function or behavior. When not using semantic HTML elements for their intended purpose and default functionality, you must use JavaScript to manage behavior.

The `aria-placeholder` is used in addition to, not instead of, a label. They have different purposes and different functionality. A label explains what kind of information is expected. Placeholder text provides a hint about the expected value.

> [!WARNING]
> Using a placeholder instead of a visible label harms accessibility and usability for many users including older users and users with cognitive, mobility, fine motor skill and vision impairments. Labels are better: they are always visible and they provide for a larger hit region to focus on the control. Placeholders have several drawbacks: they disappear when the control has any value including just white space, they can confuse users into thinking the value is pre-filled, and the default color has insufficient contrast.

> [!NOTE]
> Placeholders should only be used to show an example of the type of data that should be entered into a form; they don't replace a proper label.

## Values

- `<string>`
  - : The word or short phrase to display in a control when the control has no value.

## Associated interfaces

- [Element.ariaPlaceholder](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPlaceholder)
  - : The [`ariaPlaceholder`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPlaceholder) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-placeholder` attribute.
- [ElementInternals.ariaPlaceholder](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaPlaceholder)
  - : The [`ariaPlaceholder`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaPlaceholder) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-placeholder` attribute.

## Associated roles

Used in roles:

- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)

Inherited into roles:

- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-placeholder)

## See also

- [HTML `placeholder` attribute](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
