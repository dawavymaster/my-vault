---
title: 'MDN — ValidityState: valueMissing property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valueMissing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2763c80a10bacec61b9ae773c8feec46235f05ad86b32a723df910e2ba9ae760
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — ValidityState: valueMissing property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: badInput property](Web-API-ValidityState-badInput--2e4769532d.md) · [ValidityState: valid property](Web-API-ValidityState-valid--ceea40aa32.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valueMissing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/valuemissing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/valuemissing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.valueMissing`

## Reference text

The read-only **`valueMissing`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface indicates if a [`required`](../web-html/Web-HTML-Reference-Attributes-required--f011ed4fd1.md) control, such as an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), has an empty value.

If the `required` attribute is set, and no [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) is selected or a `<textarea>` or user-editable `<input>` is empty, the `valueMissing` property will be `true`. The property is only `true` if the field is required and has no value; if the field is not required, or if the field is required and has a value, the value is `false`.

## Value

A boolean that is `true` if the `ValidityState` is not set and the `required` attribute is.

### Missing required input value

The following example checks the validity of a [numeric input element](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md).
Constraints have been added using the [`min` attribute](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) which sets a minimum value of `18` for the input, and the [`required` attribute](../web-html/Web-HTML-Reference-Attributes-required--f011ed4fd1.md) which disallows empty values.
If the user enters any value that's not a number greater than 17, the element fails constraint validation, and the styles matching [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) are applied.

```css
input:invalid {
  outline: red solid 3px;
}
```

```css hidden
body {
  margin: 0.5rem;
}
pre {
  padding: 1rem;
  height: 2rem;
  background-color: lightgrey;
  outline: 1px solid grey;
}
```

```html
<pre id="log">Validation logged here...</pre>
<input type="number" id="age" min="18" required />
```

```js
const userInput = document.getElementById("age");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

userInput.addEventListener("input", () => {
  userInput.reportValidity();
  if (userInput.validity.valid) {
    log("Input OK…");
  } else if (userInput.validity.valueMissing) {
    log("Required field cannot be empty.");
  } else {
    log(`Bad input detected: ${userInput.validationMessage}`);
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valueMissing)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valueMissing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valueMissing)

## See also

- ValidityState [badInput](Web-API-ValidityState-badInput--2e4769532d.md), [valid](Web-API-ValidityState-valid--ceea40aa32.md) properties.
- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Regular Expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md)
