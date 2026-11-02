---
title: 'MDN — HTMLFormElement: requestSubmit() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d1fc63b8cec5b1c89cbe283c7fbd98598d723c66c09e3681d2fc38afb9d17e9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 311
---

# MDN — HTMLFormElement: requestSubmit() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Submit button](../glossary/Glossary-Submit_button--ce9ed6e1c8.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLFormElement: submit() method](Web-API-HTMLFormElement-submit--d8d2b23d62.md) · [HTMLFormElement: submit event](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/requestsubmit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/requestsubmit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLFormElement.requestSubmit`

## Reference text

The [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) method **`requestSubmit()`** requests
that the form be submitted using a specific submit button.

## Syntax

```js-nolint
requestSubmit()
requestSubmit(submitter)
```

### Parameters

- `submitter` *[optional]*
  - : A [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button) that is a member of the form.

    If the `submitter` specifies `form*` attributes, they [will override](../glossary/Glossary-Submit_button--ce9ed6e1c8.md) the form's submission behavior (e.g., `formmethod="POST"`).

    If the `submitter` has a `name` attribute or is an `{{HtmlElement('input/image', '&lt;input type="image"&gt;')}}`, its data [will be included](../glossary/Glossary-Submit_button--ce9ed6e1c8.md) in the form submission (e.g., `btnName=btnValue`).

    If you omit the `submitter` parameter, the form element itself is used as the submitter.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the specified `submitter` is not a [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button).
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified `submitter` isn't a member of the form on
    which `requestSubmit()` was called. The submitter must be either a
    descendant of the form element or must have a [`form`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
    attribute referring to the form.

## Usage notes

The obvious question is: Why does this method exist, when we've had the
[submit()](Web-API-HTMLFormElement-submit--d8d2b23d62.md) method since the dawn of time?

The answer is simple. `submit()` submits the form, but that's all it
does. `requestSubmit()`, on the other hand, acts as if a submit button were
clicked. The form's content is validated, and the form is submitted only if validation
succeeds. Once the form has been submitted, the
[submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) event is sent back to the form
object.

## Examples

In the example below, the form is submitted by attempting to send the request using
`requestSubmit()` if it's available. If a submit button with the
ID `main-submit` is found, that's used to submit the form. Otherwise, the
form is submitted with no `submitter` parameter, so it's submitted directly
by the form itself.

If, on the other hand, `requestSubmit()` isn't available, this code falls
back to calling the form's [submit()](Web-API-HTMLFormElement-submit--d8d2b23d62.md) method.

```js
let myForm = document.querySelector("form");
let submitButton = myForm.querySelector("#main-submit");

if (myForm.requestSubmit) {
  if (submitButton) {
    myForm.requestSubmit(submitButton);
  } else {
    myForm.requestSubmit();
  }
} else {
  myForm.submit();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit)
