---
title: 'MDN — HTMLButtonElement: checkValidity() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/checkValidity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4af9e7834eb870128ab1b8e1e8c9899ba9062182de23463875004760b6ccf32
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — HTMLButtonElement: checkValidity() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [HTMLButtonElement: reportValidity() method](Web-API-HTMLButtonElement-reportValidity--b31b458282.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:valid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/checkValidity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/checkvalidity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/checkvalidity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLButtonElement.checkValidity`

## Reference text

The **`checkValidity()`** method of the [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) interface returns a boolean value which indicates if the element meets any [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) rules applied to it. If false, the method also fires an [invalid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/invalid_event) event on the element. Because there's no default browser behavior for `checkValidity()`, canceling this `invalid` event has no effect. It always returns true if the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element is not a candidate for [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) (its [willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/willValidate) is `false`).

> [!NOTE]
> An HTML [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element of the `"submit"` type with a non-null [validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/validationMessage) is considered invalid, will match the CSS [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-class, and will cause `checkValidity()` to return false. Use the [HTMLButtonElement.setCustomValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/setCustomValidity) method to set the [HTMLButtonElement.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/validationMessage) to the empty string to set the [validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/validity) state to be valid.

## Syntax

```js-nolint
checkValidity()
```

### Parameters

None.

### Return value

Returns `true` if the element's value has no validity problems or if it's not a candidate for constraint validation; otherwise, returns `false`.

## Examples

In the following example, calling `checkValidity()` returns either `true` or `false`.

```js
const element = document.getElementById("myButton");
console.log(element.checkValidity());
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/checkValidity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/checkValidity)

## See also

- [HTMLButtonElement.reportValidity()](Web-API-HTMLButtonElement-reportValidity--b31b458282.md)
- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
- [Learn: Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- CSS [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-classes
