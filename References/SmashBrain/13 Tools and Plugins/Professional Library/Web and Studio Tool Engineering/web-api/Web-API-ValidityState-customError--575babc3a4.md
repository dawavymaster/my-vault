---
title: 'MDN — ValidityState: customError property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/customError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcfdae374fb437a34ff0b6770c2ca57e8b73cb71cd6061ba5b51fbc1ddbc3a6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — ValidityState: customError property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLInputElement: reportValidity() method](Web-API-HTMLInputElement-reportValidity--b7ea88b271.md) · [HTMLInputElement: setCustomValidity() method](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: badInput property](Web-API-ValidityState-badInput--2e4769532d.md) · [ValidityState: tooShort property](Web-API-ValidityState-tooShort--e32da61840.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/customError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/customerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/customerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.customError`

## Reference text

The read-only **`customError`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface returns `true` if an element doesn't meet the validation required in the custom validity set by the element's [setCustomValidity()](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) method.

## Value

A boolean that is `true` if a custom error message has been set to a non-empty string.

## Examples

### Detecting a custom error

In this example, [setCustomValidity()](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) sets a custom error message when a form submission contains user input that's considered invalid.
The "Validate input" button calls [reportValidity()](Web-API-HTMLInputElement-reportValidity--b7ea88b271.md), which displays a validation message under the element if a user enters values that do not match the [form's constraints](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md).

If you enter the text "good" or "fine" and try to validate the input, the field is marked invalid until the custom error message is cleared (set to an empty string).
For comparison, there is a [`minlength`](../web-html/Web-HTML-Reference-Attributes-minlength--2526621378.md) attribute on the input element that allows us to demonstrate the [`tooShort` validity state](Web-API-ValidityState-tooShort--e32da61840.md) when the user enters less than two characters.
When the value in the form control is invalid, even if there is no custom error, the input will have a red outline.

#### HTML

```html
<pre id="log">Validation failures logged here...</pre>
<input
  type="text"
  id="userInput"
  placeholder="How do you feel?"
  minlength="2" />
<button id="checkButton">Validate input</button>
```

#### CSS

```css
input:invalid {
  border: red solid 3px;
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

#### JavaScript

```js
const userInput = document.getElementById("userInput");
const checkButton = document.getElementById("checkButton");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

const check = (input) => {
  // Handle cases where input is too vague
  if (input.value === "good" || input.value === "fine") {
    input.setCustomValidity(`"${input.value}" is not a feeling.`);
  } else {
    // An empty string resets the custom validity state
    input.setCustomValidity("");
  }
};

userInput.addEventListener("input", () => {
  check(userInput);
});

const validateInput = () => {
  userInput.reportValidity();
  if (userInput.validity.customError) {
    // We can handle custom validity states here
    log(`Custom validity error: ${userInput.validationMessage}`);
  } else {
    log(userInput.validationMessage);
  }
};

checkButton.addEventListener("click", validateInput);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/customError)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/customError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/customError)

## See also

- ValidityState [badInput](Web-API-ValidityState-badInput--2e4769532d.md), [valid](Web-API-ValidityState-valid--ceea40aa32.md) properties.
- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
