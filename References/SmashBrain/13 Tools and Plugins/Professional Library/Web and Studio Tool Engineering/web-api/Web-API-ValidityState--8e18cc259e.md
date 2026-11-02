---
title: MDN — ValidityState
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3c912c82f5b209a481e68578ca9cdfc258b3d6692eff9fd43bf85b1f9d582fde
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 567
---

# MDN — ValidityState

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: setCustomValidity() method](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [ValidityState: badInput property](Web-API-ValidityState-badInput--2e4769532d.md) · [ValidityState: customError property](Web-API-ValidityState-customError--575babc3a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ValidityState`

## Reference text

The **`ValidityState`** interface represents the _validity states_ that an element can be in, with respect to constraint validation. Together, they help explain why an element's value fails to validate, if it's not valid.

## Instance properties

Each validity state is represented by a Boolean property. A value of `true` indicates that the corresponding validation constraint has failed, except for the `valid` property, which is `true` when the element's value obeys all constraints.

- [badInput](Web-API-ValidityState-badInput--2e4769532d.md) *[read-only]*
  - : A boolean value that is `true` if the user has provided input that the browser is unable to convert.
- [customError](Web-API-ValidityState-customError--575babc3a4.md) *[read-only]*
  - : A boolean value indicating whether the element's custom validity message has been set to a non-empty string by calling the element's [setCustomValidity()](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) method.
- [patternMismatch](Web-API-ValidityState-patternMismatch--a9bb9e3ff6.md) *[read-only]*
  - : A boolean value that is `true` if the value does not match the specified [`pattern`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), and `false` if it does match. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class.
- [rangeOverflow](Web-API-ValidityState-rangeOverflow--63f4356292.md) *[read-only]*
  - : A boolean value that is `true` if the value is greater than the maximum specified by the [`max`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, or `false` if it is less than or equal to the maximum. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) and CSS pseudo-classes.
- [rangeUnderflow](Web-API-ValidityState-rangeUnderflow--bd20a08f38.md) *[read-only]*
  - : A boolean value that is `true` if the value is less than the minimum specified by the [`min`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, or `false` if it is greater than or equal to the minimum. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes.
- [stepMismatch](Web-API-ValidityState-stepMismatch--1258246799.md) *[read-only]*
  - : A boolean value that is `true` if the value does not fit the rules determined by the [`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute (that is, it's not evenly divisible by the step value), or `false` if it does fit the step rule. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class.
- [tooLong](Web-API-ValidityState-tooLong--0a966e0bda.md) *[read-only]*
  - : A boolean value that is `true` if the value exceeds the specified `maxlength` for [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) or [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) objects, or `false` if its length is less than or equal to the maximum length. _Note: This property is never `true` in Gecko, because elements' values are prevented from being longer than `maxlength`._ If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes.
- [tooShort](Web-API-ValidityState-tooShort--e32da61840.md) *[read-only]*
  - : A boolean value that is `true` if the value fails to meet the specified `minlength` for [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) or [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) objects, or `false` if its length is greater than or equal to the minimum length. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes.
- [typeMismatch](Web-API-ValidityState-typeMismatch--837df3063e.md) *[read-only]*
  - : A boolean value that is `true` if the value is not in the required syntax (when [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is `email` or `url`), or `false` if the syntax is correct. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class.
- [valid](Web-API-ValidityState-valid--ceea40aa32.md) *[read-only]*
  - : A boolean value that is `true` if the element meets all its validation constraints, and is therefore considered to be valid, or `false` if it fails any constraint. If `true`, the element matches the [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) CSS pseudo-class; the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class otherwise.
- [valueMissing](Web-API-ValidityState-valueMissing--3b9c8bfbd9.md) *[read-only]*
  - : A boolean value that is `true` if the element has a [`required`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, but no value, or `false` otherwise. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState)

## See also

- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Tutorial: Form data validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
