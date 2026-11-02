---
title: 'MDN — HTMLInputElement: formEnctype property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formEnctype
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9377c7b5121999d38f9f4636701687f6d5629396ba5b67fcd06a16ebdc14c588
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — HTMLInputElement: formEnctype property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: formMethod property](Web-API-HTMLInputElement-formMethod--a52bbe46af.md) · [HTMLInputElement: formNoValidate property](Web-API-HTMLInputElement-formNoValidate--8f7655ce75.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formEnctype) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/formenctype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/formenctype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.formEnctype`

## Reference text

The **`formEnctype`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface is the [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) of the content sent to the server when the `<input>` with the `formEnctype` is the method of form submission. It reflects the value of the `<input>`'s [`formenctype`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

This property is valid only for [`submit`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [`image`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md) `<input>` elements.

Its value overrides the [enctype](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/enctype) property of the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) interface if the form is submitted via the input. This property can be retrieved or set. If not set, the value is the empty string (`""`).

## Value

A string.

## Examples

```js
inputElement.formEnctype = "application/x-www-form-urlencoded";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formEnctype)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formEnctype)

## See also

- [HTMLInputElement.formAction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formAction)
- [HTMLInputElement.formMethod](Web-API-HTMLInputElement-formMethod--a52bbe46af.md)
- [HTMLInputElement.formNoValidate](Web-API-HTMLInputElement-formNoValidate--8f7655ce75.md)
- [HTMLInputElement.formTarget](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formTarget)
- [HTMLFormElement.enctype](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/enctype)
- [`<input type="submit">`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md)
- [`<input type="image">`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md)
- [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md)
