---
title: 'MDN — HTMLOutputElement: setCustomValidity() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/setCustomValidity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a7f967db55dc04307eff93705ebcc33179027b7255abcae99717931835163635
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — HTMLOutputElement: setCustomValidity() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLOutputElement](Web-API-HTMLOutputElement--2103df8635.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: customError property](Web-API-ValidityState-customError--575babc3a4.md) · [ValidityState: valid property](Web-API-ValidityState-valid--ceea40aa32.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/setCustomValidity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloutputelement/setcustomvalidity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloutputelement/setcustomvalidity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLOutputElement.setCustomValidity`

## Reference text

The **`setCustomValidity()`** method of the [HTMLOutputElement](Web-API-HTMLOutputElement--2103df8635.md) interface sets the custom validity message for the [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element. Use the empty string to indicate that the element does _not_ have a custom validity error.

The `<output>` element is not a candidate for constraint validation. The [reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/reportValidity) method will not cause the custom error message to be displayed to the user, but does set the [customError](Web-API-ValidityState-customError--575babc3a4.md) property of the element's [ValidityState](Web-API-ValidityState--8e18cc259e.md) object to `true` and the [valid](Web-API-ValidityState-valid--ceea40aa32.md) property to `false`.

## Syntax

```js-nolint
setCustomValidity(string)
```

### Parameters

- `string`
  - : The string containing the error message. The empty string removes any custom validity errors.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

In this example, if the `<output>`'s [value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/value) is not a non-zero number, we set a custom error message. If it is a number, we set the custom error to an empty string:

```js
const cart = document.getElementById("cart-form");
const total = cart.elements("total");
if (parseFloat(total.value)) {
  errorOutput.setCustomValidity("");
} else {
  errorOutput.setCustomValidity("There is an error");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/setCustomValidity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/setCustomValidity)

## See also

- [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md)
- [HTMLOutputElement](Web-API-HTMLOutputElement--2103df8635.md)
- [HTMLOutputElement.validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/validity)
- [HTMLOutputElement.checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/checkValidity)
- [HTMLOutputElement.reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/reportValidity)
- [Form validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md).
- [Learn: Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- CSS [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-classes
