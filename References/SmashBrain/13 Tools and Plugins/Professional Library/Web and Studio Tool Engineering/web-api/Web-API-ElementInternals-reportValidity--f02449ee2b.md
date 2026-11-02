---
title: 'MDN — ElementInternals: reportValidity() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/reportValidity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2379696ba2b4b801656cb005d86ca66597fafc6cfdfa45ade5f90da94de474ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — ElementInternals: reportValidity() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: setValidity() method](Web-API-ElementInternals-setValidity--c57ecdc227.md) · [HTMLInputElement: invalid event](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/reportValidity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/reportvalidity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/reportvalidity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ElementInternals.reportValidity`

## Reference text

The **`reportValidity()`** method of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface checks if the element meets any [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) rules applied to it.

If `reportValidity` returns `false` then a cancelable [invalid event](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) is fired on the element.

This method behaves in a similar way to [ElementInternals.checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/checkValidity), however it additionally sends the value of [ElementInternals.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/validationMessage) to the user agent for display.

## Syntax

```js-nolint
reportValidity()
```

### Parameters

None.

### Return value

A boolean value, `true` if the element meets all validation constraints.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the element does not have its `formAssociated` property set to `true`.

## Examples

In the following example [ElementInternals.setValidity()](Web-API-ElementInternals-setValidity--c57ecdc227.md) is used to indicate that the element does not meet validation rules. Calling `reportValidity()` returns `false`, and the value "my message" is sent to the user agent for display.

After calling `setValidity` again, this time indicating that all rules are marked false, `reportValidity()` returns `true`.

```js
let element = document.getElementById("join-checkbox");
element.internals_.setValidity({ valueMissing: true }, "my message");
console.log(element.internals_.reportValidity()); // false
element.internals_.setValidity({});
console.log(element.internals_.reportValidity()); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/reportValidity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/reportValidity)
