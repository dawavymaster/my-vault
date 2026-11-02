---
title: 'MDN — HTMLFormElement: submit() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e18b8f9477085bbdaa6c9953ebc26850feb15f1d8e7017e426772e52361f622
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — HTMLFormElement: submit() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLFormElement: requestSubmit() method](Web-API-HTMLFormElement-requestSubmit--721b53c5cf.md) · [HTMLFormElement: submit event](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/submit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/submit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLFormElement.submit`

## Reference text

The **`HTMLFormElement.submit()`** method submits a given
[form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md).

This method is similar, but not identical to, activating a form's submit
[button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md). When invoking this method directly, however:

- No [submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) event is raised. In particular, the form's `onsubmit` event handler is not run.
- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) is not triggered.

The [HTMLFormElement.requestSubmit()](Web-API-HTMLFormElement-requestSubmit--721b53c5cf.md) method is identical to activating a
form's submit [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) and does not have these differences.

A form control (such as a submit button) with a `name` or `id` of `submit` will mask the form's `submit` method. Trying to call `myForm.submit();` throws an error "submit is not a function" because in this case `submit` refers to the form control which has a `name` or `id` of `submit`.

[input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) with attribute type="submit" will not be submitted with the
form when using **`HTMLFormElement.submit()`**, but it would be
submitted when you do it with original HTML form submit.

## Syntax

```js-nolint
submit()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
document.forms["my-form"].submit();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit)
