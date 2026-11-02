---
title: MDN — `minlength` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/minlength
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 05b2591c14bc53d9da61001de43bb934f9f29242d73cdc109a5ab2b851200979
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — `minlength` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState: tooShort property](../web-api/Web-API-ValidityState-tooShort--e32da61840.md) · [Using HTML form validation and the Constraint Validation API](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [`maxlength` HTML attribute](Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md) · [`pattern` HTML attribute](Web-HTML-Reference-Attributes-pattern--3d919a1cda.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/minlength) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/minlength/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/minlength/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.input.minlength', 'html.elements.textarea.minlength']`

## Reference text

The **`minlength`** attribute defines the minimum [string length](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-length--2a66ee5244.md) that the user can enter into an [input](Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md). The attribute must have an integer value of 0 or higher.

The length is measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md), which is often but not always equal to the number of characters. If no `minlength` is specified, or an invalid value is specified, the input has no minimum length. This value must be less than or equal to the value of [maxlength](Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md), otherwise the value will never be valid, as it is impossible to meet both criteria.

The input will fail constraint validation if the length of the text value of the field is less than minlength UTF-16 code units long, with [validityState.tooShort](../web-api/Web-API-ValidityState-tooShort--e32da61840.md) returning `true`. Constraint validation is only applied when the value is changed by the user. Once submission fails, some browsers will display an error message indicating the minimum length required and the current length.

`minlength` does not imply [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md); an input only violates a `minlength` constraint if the user has input a value. If an input is not `required`, an empty string can be submitted even if `minlength` is set.

[MDN InteractiveExample — HTML Demo: minlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/minlength)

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

## Examples

By adding `minlength="5"`, the value must either be empty or five characters or longer to be valid.

```html
<label for="fruit">Enter a fruit name that is at least 5 letters long</label>
<input type="text" minlength="5" id="fruit" />
```

We can use pseudoclasses to style the element based on whether the value is valid. The value will be valid as long as it is either null (empty) or five or more characters long. _Lime_ is invalid, _lemon is valid_.

```css
input {
  border: 2px solid currentColor;
}
input:invalid {
  border: 2px dashed red;
}
input:invalid:focus {
  background-image: linear-gradient(pink, lightgreen);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/minlength)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/minlength)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/minlength)

## See also

- [`maxlength`](Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md)
- [`size`](Web-HTML-Reference-Attributes-size--bbfb12b4a4.md)
- [`pattern`](Web-HTML-Reference-Attributes-pattern--3d919a1cda.md)
- [Constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
