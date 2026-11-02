---
title: MDN — `inputmode` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d9f5d8f5947e89591ec63a87c7a878f38e7b05b0ffd25a56de72fe20b321ec5b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — `inputmode` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [`contenteditable` HTML global attribute](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) · [`enterkeyhint` HTML global attribute](Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/inputmode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/inputmode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.inputmode`

## Reference text

The **`inputmode`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute that hints at the type of data that might be entered by the user while editing the element or its contents.
This allows a browser to display an appropriate virtual keyboard.

It is used primarily on [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, but is usable on any element in [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) mode.

It's important to understand that the `inputmode` attribute doesn't cause any validity requirements to be enforced on input. To require that input conforms to a particular data type, choose an appropriate [`<input>`](Web-HTML-Reference-Elements-input--468e218f3a.md) element type. For specific guidance on choosing [input](Web-HTML-Reference-Elements-input--468e218f3a.md) types, see the [Value](#value) section.

## Value

The attribute can have any of the following values:

- `none`
  - : No virtual keyboard.
    For when the page implements its own keyboard input control.
- `text` (default value)
  - : Standard input keyboard for the user's current locale.
- `decimal`
  - : Fractional numeric input keyboard containing the digits and decimal separator for the user's locale (typically <kbd>.</kbd> or <kbd>,</kbd>).
    Devices may or may not show a minus key (<kbd>-</kbd>).
- `numeric`
  - : Numeric input keyboard, but only requires the digits 0–9.
    Devices may or may not show a minus key.
- `tel`
  - : A telephone keypad input, including the digits 0–9, the asterisk (<kbd>\*</kbd>), and the pound (<kbd>#</kbd>) key.
    Inputs that _require_ a telephone number should typically use `{{HTMLElement("input/tel", '&lt;input type="tel"&gt;')}}` instead.
- `search`
  - : A virtual keyboard optimized for search input.
    For instance, the [return/submit key](https://html.spec.whatwg.org/multipage/interaction.html#input-modalities:-the-enterkeyhint-attribute) may be labeled "Search", along with possible other optimizations.
    Inputs that _require_ a search query should typically use `{{HTMLElement("input/search", '&lt;input type="search"&gt;')}}` instead.
- `email`
  - : A virtual keyboard optimized for entering email addresses.
    Typically includes the <kbd>@</kbd>character as well as other optimizations.
    Inputs that _require_ email addresses should typically use `{{HTMLElement("input/email", '&lt;input type="email"&gt;')}}` instead.
- `url`
  - : A keypad optimized for entering URLs.
    This may have the <kbd>/</kbd> key more prominent, for example.
    Enhanced features could include history access and so on.
    Inputs that _require_ a URL should typically use `{{HTMLElement("input/url", '&lt;input type="url"&gt;')}}` instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- [`enterkeyhint`](Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md) global attribute
