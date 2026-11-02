---
title: 'MDN — HTMLButtonElement: reportValidity() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/reportValidity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c51d50d6f8a3e8303a9f729a03685ec892dfa7941ab6b3fa5db9d0b5c81c6d93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — HTMLButtonElement: reportValidity() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [HTMLButtonElement: checkValidity() method](Web-API-HTMLButtonElement-checkValidity--728758aae0.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:valid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/reportValidity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/reportvalidity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/reportvalidity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLButtonElement.reportValidity`

## Reference text

The **`reportValidity()`** method of the [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) interface performs the same validity checking steps as the [checkValidity()](Web-API-HTMLButtonElement-checkValidity--728758aae0.md) method. In addition, if the [invalid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/invalid_event) event is not canceled, the browser displays the problem to the user. It always returns true if the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element is not a candidate for [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) (its [willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/willValidate) is `false`).

## Syntax

```js-nolint
reportValidity()
```

### Parameters

None.

### Return value

Returns `true` if the element's value has no validity problems or if it's not a candidate for constraint validation; otherwise, returns `false`.

### Examples

This far fetched example demonstrates how a button can be made invalid.

#### HTML

We create two buttons:

```html
<p>
  <button id="example" type="submit" value="fixed">THIS BUTTON</button>
</p>
<p>
  <button type="button" id="report">reportValidity()</button>
</p>

<p id="log"></p>
```

#### CSS

We add a bit of CSS, including `:valid` and `:invalid` styles for our button:

```css
button {
  background-color: #3333aa;
  border: none;
  font-size: 1.3rem;
  padding: 5px 10px;
  color: white;
}
button:invalid {
  background-color: #aa3333;
}
button:valid {
  background-color: #33aa33;
}
```

#### JavaScript

We include a function to toggle the value, content, and validation message of the example button:

```js
const reportButton = document.querySelector("#report");
const exampleButton = document.querySelector("#example");
const output = document.querySelector("#log");

reportButton.addEventListener("click", () => {
  const reportVal = exampleButton.reportValidity();
  output.innerHTML = `reportValidity returned: ${reportVal} <br/> custom error: ${exampleButton.validationMessage}`;
});

exampleButton.addEventListener("invalid", () => {
  console.log("Invalid event fired on exampleButton");
});

exampleButton.addEventListener("click", () => {
  if (exampleButton.value === "error") {
    breakOrFixButton("fixed");
  } else {
    breakOrFixButton("error");
  }
  output.innerHTML = `validation message: ${exampleButton.validationMessage} <br/> custom error: ${exampleButton.validationMessage}`;
});

function breakOrFixButton() {
  const state = toggleButton();
  if (state === "error") {
    exampleButton.setCustomValidity("This is a custom error message");
  } else {
    exampleButton.setCustomValidity("");
  }
}

function toggleButton() {
  if (exampleButton.value === "error") {
    exampleButton.value = "fixed";
    exampleButton.innerHTML = "No error";
  } else {
    exampleButton.value = "error";
    exampleButton.innerHTML = "Custom error";
  }
  return exampleButton.value;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/reportValidity)

The button is by default valid. Activate "THIS BUTTON" to change the value, content, and add a custom error message. Activating the "reportValidity()" button checks the validity of the button, reporting the custom error message to the user and throwing an `invalid` event if the button does not pass constraint validation due to the message.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/reportValidity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/reportValidity)

## See also

- [HTMLButtonElement.checkValidity()](Web-API-HTMLButtonElement-checkValidity--728758aae0.md)
- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
- [Learn: Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- CSS [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-classes
