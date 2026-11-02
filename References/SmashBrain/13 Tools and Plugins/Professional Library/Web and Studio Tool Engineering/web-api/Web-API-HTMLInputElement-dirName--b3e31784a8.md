---
title: 'MDN — HTMLInputElement: dirName property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/dirName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab885bb8d19f88696ab310221235577ee54a7f161f9f270f33ec6c15d9949d6f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — HTMLInputElement: dirName property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLTextAreaElement: dirName property](Web-API-HTMLTextAreaElement-dirName--b1674eea03.md) · [`dirname` HTML attribute](../web-html/Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="email">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/dirName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/dirname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/dirname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.dirName`

## Reference text

The **`dirName`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface is the directionality of the element and enables the submission of that value. It reflects the value of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element's [`dirName`](../web-html/Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md) attribute. This property can be retrieved or set.

Valid only for [`hidden`](../web-html/Web-HTML-Reference-Elements-input-hidden--c1a2e13ecb.md), [`text`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), [`search`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), [`url`](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md), [`tel`](../web-html/Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), and [`email`](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) `<input>` types, the `dirname` attribute controls how the element's directionality is submitted. When included, the form control will submit with two name/value pairs: the first being the [`name`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), and the second being the value of the [`dirname`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute as the name, with a value of `ltr` or `rtl` as set by the browser.

## Value

A string. The direction of the element.

## Examples

```js
inputElement.dirName = "rtl";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/dirName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/dirName)

## See also

- [HTMLTextAreaElement.dirName](Web-API-HTMLTextAreaElement-dirName--b1674eea03.md)
- [`dir` attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)
- [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md)
