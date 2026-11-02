---
title: MDN — Submit button
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Submit_button
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e317b204660b7cd650dab2b46d9ef5390e2089d5e1f7cb67e32d44675df4633
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — Submit button

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic native form controls](../learn_web_development/Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md) · [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Submit_button) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/submit_button/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/submit_button/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **submit button** is an [element](https://developer.mozilla.org/en-US/docs/Glossary/element) in HTML that can be used to submit a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md). The native submit button elements are:

- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) (its default `type` is `"submit"`)
- `{{HtmlElement('input/submit', '&lt;input type="submit"&gt;')}}`
- `{{HtmlElement('input/image', '&lt;input type="image"&gt;')}}`

In addition to submitting a form, a submit button can affect the form's behavior and what data is sent.

## Overriding the form's behavior

Submit buttons can override the form's submission behavior through various attributes:

- `{{HtmlElement("button#formaction", "formaction")}}`: Override the [`action`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the form.
- `{{HtmlElement("button#formenctype", "formenctype")}}`: Override the [`enctype`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the form.
- `{{HtmlElement("button#formmethod", "formmethod")}}`: Override the [`method`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the form.
- `{{HtmlElement("button#formnovalidate", "formnovalidate")}}`: Override the [`novalidate`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the form.
- `{{HtmlElement("button#formtarget", "formtarget")}}`: Override the [`target`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the form.

## Form data entries

If the submit button is a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) or `{{HtmlElement('input/submit', '&lt;input type="submit"&gt;')}}` and has a `name` attribute, the form data set will include an entry for its `name` and `value`.

If the submit button is an `{{HtmlElement('input/image', '&lt;input type="image"&gt;')}}`, the form data set will include entries for the X and Y coordinates that the user clicked on (e.g., `x=100&y=200` or `buttonName.x=123&buttonName.y=234`).

## See also

- [Basic native form controls](../learn_web_development/Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md)
- [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md)
