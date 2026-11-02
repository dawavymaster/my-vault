---
title: MDN — Caret
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Caret
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2aad97810d1af02f519fa336d430cc41b1458987c2cbe33b35052837ecdc5a22
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — Caret

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`caret-color` CSS property](../web-css/Web-CSS-Reference-Properties-caret-color--ec352452fe.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="date">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md) · [`<input type="datetime-local">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md) · [`<input type="email">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) · [`<input type="number">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Caret) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/caret/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/caret/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **caret** (sometimes called a "text cursor") is an indicator displayed on the screen to indicate where text input will be inserted.

Most user interfaces represent the caret using a thin vertical line or a character-sized box that flashes, but this can vary. This point in the text is called the **insertion point**. The word "caret" differentiates the text insertion point from the mouse cursor.

On the web, a caret is used to represent the insertion point in [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements, as well as any elements whose [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute is set, thereby allowing the contents of the element to be edited by the user.

## See also

- [Caret navigation](https://en.wikipedia.org/wiki/Caret_navigation) on Wikipedia

### CSS related to the caret

You can set the color of the caret for a given element's editable content by setting the element's CSS [caret-color](../web-css/Web-CSS-Reference-Properties-caret-color--ec352452fe.md) property to the appropriate [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value.

### HTML elements that may present a caret

These elements provide text entry fields or boxes and therefore make use of the caret.

- [`<input type="text">`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md)
- [`<input type="password">`](../web-html/Web-HTML-Reference-Elements-input-password--27217395f4.md)
- [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)
- [`<input type="date">`](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [`<input type="time">`](../web-html/Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), and [`<input type="datetime-local">`](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
- [`<input type="number">`](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md), [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)
- [`<input type="email">`](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), [`<input type="tel">`](../web-html/Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), and [`<input type="url">`](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md)
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- Any element with its [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set
