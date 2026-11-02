---
title: 'MDN — ElementInternals: setValidity() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setValidity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9fbc261e258b5b28e55379d944289db915378f711407bd4cde4b92101cde0172
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 615
---

# MDN — ElementInternals: setValidity() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ElementInternals](Web-API-ElementInternals--16e3c71127.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: setCustomValidity() method](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setValidity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/setvalidity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/elementinternals/setvalidity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ElementInternals.setValidity`

## Reference text

The **`setValidity()`** method of the [ElementInternals](Web-API-ElementInternals--16e3c71127.md) interface sets the validity of the element.

## Syntax

```js-nolint
setValidity(flags)
setValidity(flags, message)
setValidity(flags, message, anchor)
```

### Parameters

- `flags` *[optional]*
  - : A dictionary object containing one or more flags indicating the validity state of the element:
    - `valueMissing`
      - : A boolean value that is `true` if the element has a [`required`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, but no value, or `false` otherwise. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class.
    - `typeMismatch`
      - : A boolean value that is `true` if the value is not in the required syntax (when [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is `email` or `url`), or `false` if the syntax is correct. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class.
    - `patternMismatch`
      - : A boolean value that is `true` if the value does not match the specified [`pattern`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), and `false` if it does match. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class.
    - `tooLong`
      - : A boolean value that is `true` if the value exceeds the specified `maxlength` for [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) or [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) objects, or `false` if its length is less than or equal to the maximum length. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes.
    - `tooShort`
      - : A boolean value that is `true` if the value fails to meet the specified `minlength` for [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) or [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) objects, or `false` if its length is greater than or equal to the minimum length. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes.
    - `rangeUnderflow`
      - : A boolean value that is `true` if the value is less than the minimum specified by the [`min`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, or `false` if it is greater than or equal to the minimum. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes.
    - `rangeOverflow`
      - : A boolean value that is `true` if the value is greater than the maximum specified by the [`max`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, or `false` if it is less than or equal to the maximum. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) and CSS pseudo-classes.
    - `stepMismatch`
      - : A boolean value that is `true` if the value does not fit the rules determined by the [`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute (that is, it's not evenly divisible by the step value), or `false` if it does fit the step rule. If `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes.
    - `badInput`
      - : A boolean value that is `true` if the user has provided input that the browser is unable to convert.
    - `customError`
      - : A boolean value indicating whether the element's custom validity message has been set to a non-empty string by calling the element's [setCustomValidity()](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) method.

    > [!NOTE]
    > To set all flags to `false`, indicating that this element passes all constraints validation, pass in an empty object `{}`. In this case, you do not need to also pass a `message`.

- `message` *[optional]*
  - : A string containing a message, which will be set if any `flags` are `true`. This parameter is only optional if all `flags` are `false`.
- `anchor` *[optional]*
  - : An [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) which can be used by the user agent to report problems with this form submission.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the element does not have its `formAssociated` property set to `true`.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if one or more `flags` is `true`.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `anchor` is given, but the anchor is not a shadow-including descendant of the element.

## Examples

In the following example `setValidity` is called with an empty `flags` parameter to indicate that the element meets constraint validation rules.

```js
this.internals_.setValidity({});
```

In the following example `setValidity` is called with the flag `valueMissing` set to `true`. A `message` parameter must then also be passed containing a message.

```js
this.internals_.setValidity({ valueMissing: true }, "my message");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setValidity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/setValidity)
