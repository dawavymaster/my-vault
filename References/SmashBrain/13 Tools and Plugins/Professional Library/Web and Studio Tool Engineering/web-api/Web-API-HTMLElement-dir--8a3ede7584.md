---
title: 'MDN — HTMLElement: dir property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dir
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b98a6299d0c145fee92a900106415c9e80d678d117381a0b68e1cb138554a0c0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — HTMLElement: dir property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`direction` CSS property](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`:dir()` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--dir--09037649a1.md) · [`dir` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dir) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/dir/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/dir/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.dir`

## Reference text

The **`HTMLElement.dir`** property indicates the text writing directionality of the content of the current element. It reflects the element's [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) attribute.

Note that if the `dir` attribute is unspecified, the element itself may still inherit directionality from its parent. However, that inherited directionality is not reflected by this property's value.

The text writing directionality of an element is which direction that text goes (for support of different language systems). Arabic languages and Hebrew are typical languages using the RTL directionality.

## Value

One of the following:

- `"ltr"`
  - : Left-to-right writing direction.
- `"rtl"`
  - : Right-to-left writing direction.
- `"auto"`
  - : The direction of the element must be determined based on the contents of the element.
- `""`
  - : The default value; the directionality is inherited from the parent element.

## Examples

```js
const para = document.getElementById("para1");
para.dir = "rtl";
// change the text direction on a paragraph identified as "para1"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dir)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dir)

## See also

- [document.dir](https://developer.mozilla.org/en-US/docs/Web/API/document/dir)
- HTML [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)
  global attribute
- CSS [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) property
- CSS [:dir](../web-css/Web-CSS-Reference-Selectors--dir--09037649a1.md) pseudo-class
