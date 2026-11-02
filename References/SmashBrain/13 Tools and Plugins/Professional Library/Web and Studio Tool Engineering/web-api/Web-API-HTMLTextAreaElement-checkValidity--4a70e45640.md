---
title: 'MDN — HTMLTextAreaElement: checkValidity() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/checkValidity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b6ebd7596d0989b4c80bbf6ad8379c881c37b38e77056446f6085b26fa384ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — HTMLTextAreaElement: checkValidity() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:valid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/checkValidity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/checkvalidity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/checkvalidity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLTextAreaElement.checkValidity`

## Reference text

The **`checkValidity()`** method of the [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) interface returns a boolean value which indicates if the element meets any [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) rules applied to it. If false, the method also fires an [invalid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/invalid_event) event on the element. Because there's no default browser behavior for `checkValidity()`, canceling this `invalid` event has no effect.

> [!NOTE]
> An HTML [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element with a non-null [validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/validationMessage) is considered invalid, will match the CSS [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-class, and will cause `checkValidity()` to return false. Use the [HTMLTextAreaElement.setCustomValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setCustomValidity) method to set the [HTMLTextAreaElement.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/validationMessage) to the empty string to set the [validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/validity) state to be valid.

## Syntax

```js-nolint
checkValidity()
```

### Parameters

None.

### Return value

Returns `true` if the element's value has no validity problems; otherwise, returns `false`.

## Examples

In the following example, calling `checkValidity()` returns either `true` or `false`.

```js
const element = document.getElementById("myTextArea");
console.log(element.checkValidity());
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/checkValidity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/checkValidity)

## See also

- [HTMLTextAreaElement.reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/reportValidity)
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
- [Learn: Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- CSS [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-classes
