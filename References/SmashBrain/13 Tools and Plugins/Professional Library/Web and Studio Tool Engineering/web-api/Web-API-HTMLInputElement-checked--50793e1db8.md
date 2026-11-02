---
title: 'MDN — HTMLInputElement: checked property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/checked
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cff36f43c59b43fc7c8f08672eeb9b3af19dd8de028039404b167f71261bbc0f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — HTMLInputElement: checked property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: valueMissing property](Web-API-ValidityState-valueMissing--3b9c8bfbd9.md) · [`:checked` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="checkbox">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/checked) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/checked/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/checked/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.checked`

## Reference text

The **`checked`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface specifies the current checkedness of the element; that is, whether the form control is checked or not.

The boolean `checked` property is relevant to the `radio` ([`<input type="radio">`](../web-html/Web-HTML-Reference-Elements-input-radio--0b301d254c.md)) and `checkbox` ([`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md)) input types.

The presence of the HTML [`checked`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute indicates the checkbox is checked by default. It does not indicate whether this checkbox is currently checked: if the checkbox's state is changed, this content attribute does not reflect the change; only the `HTMLInputElement`'s `checked` IDL property is updated. The `checked` attribute is reflected by the [defaultChecked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultChecked) property.

When a radio input `checked` property is `true`, all other radio inputs with the same [name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/name) are `false`. If any radio button in a same-named group of radio buttons is [required](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/required), as long as one button in the group is `checked`, the [ValidityState](Web-API-ValidityState--8e18cc259e.md) object's read-only [valueMissing](Web-API-ValidityState-valueMissing--3b9c8bfbd9.md) property for each radio button in the group will be `false`.

A checkbox's value is only included in the submitted data upon form submission if `checked` is true. The value of the [HTMLInputElement.indeterminate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/indeterminate) property has no effect on a checkbox's `checked` value.

## Value

A boolean.

## Examples

```js
const inputElement = document.getElementById("contactMail");
console.log(inputElement.checked);
inputElement.checked = true;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/checked)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/checked)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement.validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/validity)
- [:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md) pseudo-class
