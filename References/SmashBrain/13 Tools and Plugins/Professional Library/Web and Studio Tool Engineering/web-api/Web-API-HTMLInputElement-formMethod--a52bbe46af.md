---
title: 'MDN — HTMLInputElement: formMethod property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formMethod
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ad2327b556728d2c8050c612a6482c30c57963deafc1858be5313ca005b9cb3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — HTMLInputElement: formMethod property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: formEnctype property](Web-API-HTMLInputElement-formEnctype--56b6e350b3.md) · [HTMLInputElement: formNoValidate property](Web-API-HTMLInputElement-formNoValidate--8f7655ce75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formMethod) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/formmethod/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/formmethod/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.formMethod`

## Reference text

The **`formMethod`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface is the [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) method used to submit the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) if the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element is the control that submits the form. It reflects the value of the `<input>`'s [`formmethod`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

This property is valid only for [`submit`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [`image`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md) `<input>` elements.

The value overrides the [method](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/method) property of the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) interface if the form is submitted via the input. This property can be retrieved or set. If set with an empty or invalid value, the invalid default value is `"get"`. If not set at all, the value is the empty string (`""`).

## Value

A string; `"post"`, `"get"`, `"dialog"`, or `""`.

## Examples

```js
inputElement.formMethod = "post";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formMethod)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formMethod)

## See also

- [HTMLInputElement.formAction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formAction)
- [HTMLInputElement.formEnctype](Web-API-HTMLInputElement-formEnctype--56b6e350b3.md)
- [HTMLInputElement.formNoValidate](Web-API-HTMLInputElement-formNoValidate--8f7655ce75.md)
- [HTMLInputElement.formTarget](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formTarget)
- [HTMLFormElement.method](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/method)
- [`<input type="submit">`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md)
- [`<input type="image">`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md)
- [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md)
