---
title: 'MDN — HTMLTextAreaElement: dirName property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/dirName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe4eb8a4ea52768e3e0a534786ac19e87146272da20d3a77257fe791feba1238
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — HTMLTextAreaElement: dirName property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [HTMLInputElement: dirName property](Web-API-HTMLInputElement-dirName--b3e31784a8.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [`dirname` HTML attribute](../web-html/Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md) · [`<textarea>` HTML textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) · [`dir` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/dirName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/dirname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/dirname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLTextAreaElement.dirName`

## Reference text

The **`dirName`** property of the [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) interface is the directionality of the element. It reflects the value of the [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element's [`dirName`](../web-html/Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md) attribute. This property can be retrieved or set.

The `dirname` attribute controls how the element's directionality is submitted. When included, the form control will submit with two name/value pairs: the first being the [`name`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/name) and [`value`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/value) of the `<textarea>`, and the second being the value of the [`dirname`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute as the name, with a value of `ltr` or `rtl` as set by the browser.

## Value

A string. The direction of the element.

## Examples

```js
textareaElement.dirName = "rtl";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/dirName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/dirName)

## See also

- [HTMLInputElement.dirName](Web-API-HTMLInputElement-dirName--b3e31784a8.md)
- [`dir` attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)
- [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md)
