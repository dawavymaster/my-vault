---
title: 'MDN — HTMLFieldSetElement: validity property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/validity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 815c2df76ec92d82353931993739d34507d44d7ca0ea3ef8a54cd4ae9e5a279e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — HTMLFieldSetElement: validity property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLFieldSetElement](Web-API-HTMLFieldSetElement--659ecf7946.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: customError property](Web-API-ValidityState-customError--575babc3a4.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:valid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/validity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlfieldsetelement/validity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlfieldsetelement/validity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLFieldSetElement.validity`

## Reference text

The **`validity`** read-only property of the [HTMLFieldSetElement](Web-API-HTMLFieldSetElement--659ecf7946.md) interface returns a [ValidityState](Web-API-ValidityState--8e18cc259e.md) object that represents the validity states this element is in. Although [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) elements are never candidates for [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md), the validity state may still be invalid if a custom validity message has been set.

> [!NOTE]
> The [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-classes are applied to `<fieldset>` elements based on the validity of its descendant form controls, not the fieldset itself.

## Value

A [ValidityState](Web-API-ValidityState--8e18cc259e.md) object.

## Examples

The following example demonstrates that a `<fieldset>` is in an invalid state when a [customError](Web-API-ValidityState-customError--575babc3a4.md) is set; in this state, [checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/checkValidity) returns `true` while the `validityState`'s `valid` property is `false`.

```js
const fieldSet = document.getElementById("myFieldSet");
fieldSet.setCustomValidity("This fieldset is invalid.");
const validityState = fieldSet.validity;
console.log(validityState.valid); // false
console.log(validityState.customError); // true
console.log(fieldSet.checkValidity()); // true
```

> [!NOTE]
> The [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-classes are applied to `<fieldset>` elements based on the validity of its descendant form controls, not the fieldset itself.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/validity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/validity)

## See also

- [HTMLFieldSetElement.checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/checkValidity)
- [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
- [Learn: Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
