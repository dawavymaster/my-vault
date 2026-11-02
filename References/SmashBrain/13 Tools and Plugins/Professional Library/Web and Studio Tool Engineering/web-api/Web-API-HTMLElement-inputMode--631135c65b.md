---
title: 'MDN — HTMLElement: inputMode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/inputMode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5fa587815941f1aea044742e29681b171398f8a0531c096bc258b87f8f01a67b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — HTMLElement: inputMode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`contenteditable` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) · [`inputmode` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/inputMode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/inputmode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/inputmode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.inputMode`

## Reference text

The [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) property **`inputMode`** reflects the value of the element's [`inputmode`](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) attribute.

It provides a hint about the type of data that might be entered by the user while editing the element or its contents. This allows the browser to display an appropriate virtual keyboard.

It is used primarily on [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements, but is usable on any element in [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) mode.

## Value

This attribute may have one of the following values:

- `decimal`
  - : Fractional numeric input keyboard that contains the digits and decimal separator for the user's locale (typically <kbd>.</kbd> or <kbd>,</kbd>).
- `email`
  - : A virtual keyboard optimized for entering email addresses.
    Typically includes the <kbd>@</kbd>character as well as other optimizations.
- `none`
  - : No virtual keyboard. This is used when the page implements its own keyboard input control.
- `numeric`
  - : Numeric input keyboard that only requires the digits 0–9.
    Devices may or may not show a minus key.
- `search`
  - : A virtual keyboard optimized for search input.
    For instance, the [return/submit key](https://html.spec.whatwg.org/multipage/interaction.html#input-modalities:-the-enterkeyhint-attribute) may be labeled "Search".
- `tel`
  - : A telephone keypad input that includes the digits 0–9, the asterisk (<kbd>\*</kbd>), and the pound (<kbd>#</kbd>) key.
- `text`
  - : Standard input keyboard for the user's current locale.
- `url`
  - : A keypad optimized for entering URLs.
    This may have the <kbd>/</kbd> key more prominent, for example.

For details on the usage of this attribute, see the page for the [`inputmode`](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) HTML attribute that this property reflects.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/inputMode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/inputMode)

## See also

- [inputmode](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) attribute
