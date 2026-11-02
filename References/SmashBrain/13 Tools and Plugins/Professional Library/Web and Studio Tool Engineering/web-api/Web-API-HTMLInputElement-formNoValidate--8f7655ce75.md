---
title: 'MDN — HTMLInputElement: formNoValidate property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formNoValidate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9297bc22d2526717a477b193526cb79f3a8524593a15e841daefc69b297866e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — HTMLInputElement: formNoValidate property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: checkValidity() method](Web-API-HTMLInputElement-checkValidity--2cc7ce0b6f.md) · [HTMLInputElement: formEnctype property](Web-API-HTMLInputElement-formEnctype--56b6e350b3.md) · [HTMLInputElement: formMethod property](Web-API-HTMLInputElement-formMethod--a52bbe46af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formNoValidate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/formnovalidate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/formnovalidate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.formNoValidate`

## Reference text

The **`formNoValidate`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface is a boolean value indicating if the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) will bypass [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) when submitted via the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md). It reflects the `<input>` element's [`formnovalidate`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

This property is valid only for [`submit`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [`image`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md) `<input>` elements.

Its value overrides the [noValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/noValidate) property of the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) interface if the form is submitted via the input. This property can be retrieved or set.

## Value

A boolean.

## Examples

```js
const inputElement = document.getElementById("myInput");
console.log(inputElement.formNoValidate);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formNoValidate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formNoValidate)

## See also

- [HTMLInputElement.reportValidity()](Web-API-HTMLInputElement-reportValidity--b7ea88b271.md)
- [HTMLInputElement.checkValidity()](Web-API-HTMLInputElement-checkValidity--2cc7ce0b6f.md)
- [HTMLInputElement.formAction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formAction)
- [HTMLInputElement.formEnctype](Web-API-HTMLInputElement-formEnctype--56b6e350b3.md)
- [HTMLInputElement.formMethod](Web-API-HTMLInputElement-formMethod--a52bbe46af.md)
- [HTMLInputElement.formTarget](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formTarget)
- [`<input type="submit">`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md)
- [`<input type="image">`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
- [HTMLFormElement.noValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/noValidate)
- [HTMLButtonElement.formNoValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/formNoValidate)
- [Learn: Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Guide: Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
