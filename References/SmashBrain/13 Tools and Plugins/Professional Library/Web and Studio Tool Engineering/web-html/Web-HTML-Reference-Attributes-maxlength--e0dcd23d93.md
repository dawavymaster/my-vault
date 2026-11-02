---
title: MDN — `maxlength` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20f244c005b2b4f107dc48c8d8d39f7eb8f3cb58112aa91f5110ee76525d7131
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — `maxlength` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) · [ValidityState: tooLong property](../web-api/Web-API-ValidityState-tooLong--0a966e0bda.md) · [Using HTML form validation and the Constraint Validation API](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [`minlength` HTML attribute](Web-HTML-Reference-Attributes-minlength--2526621378.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/maxlength/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/maxlength/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.input.maxlength', 'html.elements.textarea.maxlength']`

## Reference text

The **`maxlength`** attribute defines the maximum [string length](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-length--2a66ee5244.md) that the user can enter into an [input](Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md). The attribute must have an integer value of 0 or higher.

The length is measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md), which is often but not always equal to the number of characters. If no `maxlength` is specified, or an invalid value is specified, the input has no maximum length.

Any `maxlength` value must be greater than or equal to the value of [`minlength`](Web-HTML-Reference-Attributes-minlength--2526621378.md), if present and valid. The input will fail constraint validation if the length of the text value of the field is greater than maxlength UTF-16 code units long. Constraint validation is only applied when the value is changed by the user.

[MDN InteractiveExample — HTML Demo: maxlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength)

```html interactive-example
<label for="name">Product name:</label>
<input
  id="name"
  name="name"
  type="text"
  value="Shampoo"
  minlength="3"
  maxlength="20"
  required />

<label for="description">Product description:</label>
<textarea
  id="description"
  name="description"
  minlength="10"
  maxlength="40"
  required></textarea>
```

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

input:valid,
textarea:valid {
  background-color: palegreen;
}
```

## Description

### Constraint validation

While the browser will generally prevent user from entering more text than the maxlength attribute allows, should the length be longer than the maxlength allows, the read-only [tooLong](../web-api/Web-API-ValidityState-tooLong--0a966e0bda.md) property of a [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) object will be true.

## Examples

```html
<input type="password" maxlength="4" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength)

## See also

- [`minlength`](Web-HTML-Reference-Attributes-minlength--2526621378.md)
- [`size`](Web-HTML-Reference-Attributes-size--bbfb12b4a4.md)
- [`pattern`](Web-HTML-Reference-Attributes-pattern--3d919a1cda.md)
- [Constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
