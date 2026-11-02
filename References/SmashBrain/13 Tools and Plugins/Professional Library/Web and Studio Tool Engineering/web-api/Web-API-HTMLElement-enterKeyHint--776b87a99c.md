---
title: 'MDN — HTMLElement: enterKeyHint property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/enterKeyHint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 356a0d891b11d2b958764e4452f81b18e4821d0efc4fec910bfaffbaa777c246
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — HTMLElement: enterKeyHint property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`enterkeyhint` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/enterKeyHint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/enterkeyhint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/enterkeyhint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.enterKeyHint`

## Reference text

The **`enterKeyHint`** property is an enumerated property defining
what action label (or icon) to present for the enter key on virtual keyboards.
It reflects the [`enterkeyhint`](../web-html/Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md)
HTML global attribute and is an enumerated property, only accepting the following values
as a string:

- `'enter'` typically indicating inserting a new line.
- `'done'` typically meaning there is nothing more to input and the input method editor (IME) will be closed.
- `'go'` typically meaning to take the user to the target of the text they typed.
- `'next'` typically taking the user to the next field that will accept text.
- `'previous'` typically taking the user to the previous field that will accept text.
- `'search'` typically taking the user to the results of searching for the text they have typed.
- `'send'` typically delivering the text to its target.

If no `enterKeyHint` value has been specified or if it was set to a different value than the allowed ones, it will return an empty string.

## Examples

Give a virtual keyboard a hint how to label the enter key (might render as <kbd>Send</kbd> and <kbd>Search</kbd>, depending on the OS or the user's language).

```js
const send = document.getElementById("sendInput");
const search = document.getElementById("searchInput");

send.enterKeyHint = "send";
search.enterKeyHint = "search";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/enterKeyHint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/enterKeyHint)

## See also

- [`enterkeyhint`](../web-html/Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md) HTML global attribute
