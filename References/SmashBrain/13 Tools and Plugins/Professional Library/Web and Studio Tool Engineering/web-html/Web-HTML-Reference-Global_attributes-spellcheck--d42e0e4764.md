---
title: MDN — `spellcheck` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/spellcheck
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e10e58738fc4541278477f541b7a5c7a868491f3ae41e2041738c1cff7e36ad3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — `spellcheck` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [`autocorrect` HTML global attribute](Web-HTML-Reference-Global_attributes-autocorrect--fae471d592.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/spellcheck) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/spellcheck/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/spellcheck/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.spellcheck`

## Reference text

The **`spellcheck`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute that defines whether the element may be checked for spelling errors.

> [!NOTE]
> This attribute is merely a hint for the browser: browsers are not required to check for spelling errors. Typically non-editable elements are not checked for spelling errors, even if the `spellcheck` attribute is set to `true` and the browser supports spellchecking.

[MDN InteractiveExample — HTML Demo: spellcheck](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/spellcheck)

<!-- cSpell:ignore exampull checkd spellung -->

```html interactive-example
<textarea spellcheck="true">
This exampull will be checkd fur spellung when you try to edit it.</textarea>

<textarea spellcheck="false">
This exampull will nut be checkd fur spellung when you try to edit it.</textarea>
```

It may have the following values:

- empty string or `true`, which indicates that the element should be, if possible, checked for spelling errors;
- `false`, which indicates that the element should not be checked for spelling errors.

If this attribute is not set, its default value is element-type and browser-defined. This default value may also be _inherited_, which means that the element content will be checked for spelling errors only if its nearest ancestor has a _spellcheck_ state of `true`.

## Security and privacy concerns

Using spellchecking can have consequences for users' security and privacy.
The specification does not regulate _how_ spellchecking is done and the content of the element may be sent to a third party for spellchecking results (see [enhanced spellchecking and "spell-jacking"](https://www.comparitech.com/blog/information-security/what-is-spell-jacking/)).

You should consider setting `spellcheck` to `false` for elements that can contain sensitive information.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/spellcheck)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/spellcheck)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- [`autocorrect`](Web-HTML-Reference-Global_attributes-autocorrect--fae471d592.md).
