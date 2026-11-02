---
title: MDN — `writingsuggestions` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/writingsuggestions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 539b689bcb7a665605b24054ea0cfa94dc162b7df1cf06db73089d6ae8973ee1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — `writingsuggestions` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [`autocomplete` HTML attribute](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) · [`<datalist>` HTML data list element](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<textarea>` HTML textarea element](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/writingsuggestions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/writingsuggestions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/writingsuggestions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.writingsuggestions`

## Reference text

The **`writingsuggestions`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicating if browser-provided writing suggestions should be enabled under the scope of the element or not.

Some browsers provide writing suggestions to users as they type in editable fields. Suggestions usually appear as grayed-out text positioned after the text cursor, completing the user's sentence. While this can be helpful to users, developers might want to turn writing suggestions off in some cases, such as when providing site-specific writing suggestions.

The `writingsuggestions` attribute can be set on editable fields such as [input](Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements, or on other HTML elements to control the behavior of the browser's suggestions on sections of a page, or on the entire page.

## Syntax

In browsers that support them, writing suggestions are enabled by default. To disable them, set the `writingsuggestions` attribute's value to `false`. Setting the attribute's value to `true`, or omitting the value, enables writing suggestions.

To disable writing suggestions:

```html
<input type="text" writingsuggestions="false" />
```

To enable writing suggestions:

```html
<input type="text" />
<input type="text" writingsuggestions />
<input type="text" writingsuggestions="true" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/writingsuggestions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/writingsuggestions)

## See also

- [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) attribute
- [`spellcheck`](Web-HTML-Reference-Global_attributes-spellcheck--d42e0e4764.md) attribute
- [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) and [`list`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute
