---
title: 'MDN — HTMLInputElement: setCustomValidity() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setCustomValidity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 56e135aa699447cdc005fb371cc9a858aa34c4214264b06cb1d7316c5a212db3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — HTMLInputElement: setCustomValidity() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLInputElement: reportValidity() method](Web-API-HTMLInputElement-reportValidity--b7ea88b271.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setCustomValidity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/setcustomvalidity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/setcustomvalidity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLInputElement.setCustomValidity`

## Reference text

The **`HTMLInputElement.setCustomValidity()`** method sets a custom validity message for the element.

## Syntax

```js-nolint
setCustomValidity(message)
```

### Parameters

- `message`
  - : The message to use for validity errors.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

None.

## Examples

In this example, we pass the ID of an input element and set different error
messages depending on whether the value is missing, too low, or too high. Note
that the message will not be displayed immediately. Attempting to submit the
form will display the message, or you can call the
[`reportValidity()`](Web-API-HTMLInputElement-reportValidity--b7ea88b271.md) method
on the element.

```js
function validate(inputID) {
  const input = document.getElementById(inputID);
  const validityState = input.validity;

  if (validityState.valueMissing) {
    input.setCustomValidity("You gotta fill this out, yo!");
  } else if (validityState.rangeUnderflow) {
    input.setCustomValidity("We need a higher number!");
  } else if (validityState.rangeOverflow) {
    input.setCustomValidity("That's too high!");
  } else {
    input.setCustomValidity("");
  }

  input.reportValidity();
}
```

It's vital to set the message to an empty string if there are no errors. As long as the
error message is not empty, the form will not pass validation and will not be
submitted.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setCustomValidity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setCustomValidity)

## See also

- [Learn: Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [ValidityState](Web-API-ValidityState--8e18cc259e.md)
