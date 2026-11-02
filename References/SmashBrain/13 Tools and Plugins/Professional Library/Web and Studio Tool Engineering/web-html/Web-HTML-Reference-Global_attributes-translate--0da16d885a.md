---
title: MDN — `translate` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/translate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: be44ab15b47bd50f59f3a120ac44eb04b8eb4663a14307a172b0263029f9abda
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — `translate` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Text](../web-api/Web-API-Text--2792566aeb.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [`lang` HTML global attribute](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/translate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/translate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/translate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.translate`

## Reference text

The **`translate`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute that is used to specify whether an element's _translatable attribute_ values and its [Text](../web-api/Web-API-Text--2792566aeb.md) node children should be translated when the page is localized, or whether to leave them unchanged.

It can have the following values:

- empty string or `yes`, which indicates that the element should be translated when the page is localized.
- `no`, which indicates that the element must not be translated.

Although not all browsers recognize this attribute, it is respected by automatic translation systems such as Google Translate, and may also be respected by tools used by human translators. As such it's important that web authors use this attribute to mark content that should not be translated.

## Examples

In this example, the `translate` attribute is used to ask translation tools not to translate the company's brand name in the footer.

```html
<footer>
  <small>© 2020 <span translate="no">BrandName</span></small>
</footer>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/translate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/translate)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- The [HTMLElement.translate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/translate) property that reflects this attribute.
- [Using HTML's translate attribute](https://www.w3.org/International/questions/qa-translate-flag).
- HTML [`lang`](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute
