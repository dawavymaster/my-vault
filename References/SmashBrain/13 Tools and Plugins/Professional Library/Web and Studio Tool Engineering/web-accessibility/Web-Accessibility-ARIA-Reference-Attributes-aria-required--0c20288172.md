---
title: 'MDN — ARIA: aria-required attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-required
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 209c2e603e5197689631ed7a4d822437f70467e73ddb829300c0fb2a8ec68521
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 832
---

# MDN — ARIA: aria-required attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaRequired property](../web-api/Web-API-ElementInternals-ariaRequired--4743c8376d.md) · [ARIA: aria-invalid attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: checkbox role](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-required) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-required/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-required/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-required`

## Reference text

The `aria-required` attribute indicates that user input is required on the element before a form may be submitted.

## Description

When a semantic HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) must have a value, it should have the [`required`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute applied to it. The HTML `required` attribute disables submitting the form unless the required form controls have valid values, while ensuring those navigating with the aid of assistive technologies understand which semantic form controls need valid content.

When form controls are created using non-semantic elements, such as a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) with a [role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) of [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md), the `aria-required` attribute should be included, with a value of `true`, to indicate to assistive technologies that user input is required on the element for the form to be submittable. The `aria-required` attribute can be used with HTML form elements; it is not limited to elements that have an ARIA role assigned.

Similar to the HTML `required` attribute set on semantic HTML form controls, the `aria-required` attribute explicitly conveys to assistive technologies that the element is required before a form may be submitted. The `required` attribute on a semantic HTML form control will prevent the form control from being submitted if no value is present — providing native error messaging in some browsers if a required value is invalid when the user attempts to submit the form. The `aria-required` attribute, like all ARIA states and properties, has no impact on element functionality. Functionality and behavior must be added in with JavaScript.

> [!NOTE]
> ARIA only modifies the accessibility tree, modifying how assistive technology presents content to users. ARIA does not change anything about an element's function or behavior. When not using semantic HTML elements for their intended purpose and default functionality, you must use JavaScript to manage behavior, focus, and ARIA states.

The CSS [:required](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md) and [:optional](../web-css/Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md) pseudoclasses match [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements based on whether they are required or optional, respectively. When using non-semantic elements as form controls, you don't get this CSS pseudoclass selector benefit. You can, however, use attribute selectors if the attribute is present: `[aria-required="true"]` or `[aria-required="false"]`.

If a form contains both required and optional form elements, the required elements should be indicated visually using a treatment that does not rely solely on color to convey meaning. Typically, descriptive text and/or an icon are used.

> [!NOTE]
> Which elements are required should be apparent to all users. Ensure the visual presentation indicates the form control is required in a consistent, visible manner, remembering that color is not enough to convey information.

## Examples

The attribute should be added to the form-control role. If the user needs to fill in an email address [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), include `aria-required="true"` on the textbox.

```html
<div id="tbLabel">Email Address *</div>
<div
  role="textbox"
  contenteditable
  aria-labelledby="tblabel"
  aria-required="true"
  id="email1"></div>
```

> [!NOTE]
> If the field's label already contains the word "required", it is recommended to leave out the `aria-required` attribute. This avoids that screen readers read out the term "required" twice.

In this example, JavaScript must be used to prevent the containing form from being submitted if the textbox has no content.

This could be written semantically, without the need for JavaScript:

```html
<label for="email1">Email Address (required)</label>
<input type="email" id="email1" required />
```

## Values

- `true`
  - : The element requires a value or must be checked for the form to be submittable.
- `false`
  - : The element is not required.

## Associated interfaces

- [Element.ariaRequired](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRequired)
  - : The [`ariaRequired`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaRequired) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-required` attribute.
- [ElementInternals.ariaRequired](../web-api/Web-API-ElementInternals-ariaRequired--4743c8376d.md)
  - : The [`ariaRequired`](../web-api/Web-API-ElementInternals-ariaRequired--4743c8376d.md) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-required` attribute.

## Associated roles

Used in roles:

- [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)

Inherits into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-required)

## See also

- HTML [`required`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute
- [`:optional` pseudoclass](../web-css/Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)
- [`:required` pseudoclass](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md)
- [`aria-invalid` attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md)
- [MDN Understanding WCAG, Guideline 3.3 explanations](Web-Accessibility-Guides-Understanding_WCAG-Understandable--a99c2fe71c.md)
- [Understanding Success Criterion 3.3.2 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/minimize-error-cues.html)
