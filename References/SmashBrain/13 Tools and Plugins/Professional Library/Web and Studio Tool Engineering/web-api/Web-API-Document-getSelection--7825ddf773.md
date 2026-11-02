---
title: 'MDN — Document: getSelection() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/getSelection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d1b1e409f42989d6f1f677190fb6863fa38b97376e828278a90437106533015f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — Document: getSelection() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: activeElement property](Web-API-Document-activeElement--321982e57d.md) · [HTMLInputElement: setSelectionRange() method](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md) · [Selection](Web-API-Selection--72c9e5cc5c.md) · [Window: alert() method](Web-API-Window-alert--b0356be752.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/getSelection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getselection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/getselection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.getSelection`

## Reference text

The **`getSelection()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface returns the [Selection](Web-API-Selection--72c9e5cc5c.md) object associated with this document, representing the range of text selected by the user, or the current position of the caret.

## Syntax

```js-nolint
getSelection()
```

### Parameters

None.

### Return value

A [Selection](Web-API-Selection--72c9e5cc5c.md) object, or `null` if the document has no [browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) (for example, it is the document of an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) that is not attached to a document).

## Examples

### Getting a Selection object

```js
const selection = document.getSelection();
const selRange = selection.getRangeAt(0);
// do stuff with the range

console.log(selection); // Selection object
```

### String representation of the Selection object

Some functions (like [Window.alert()](Web-API-Window-alert--b0356be752.md)) call [toString()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md)
automatically and the returned value is passed to the function. As a consequence, this will return the selected text
and not the `Selection` object:

```js
alert(selection);
```

However, not all functions call `toString()` automatically.
To use a `Selection` object as a string, call its `toString()` method directly:

```js
let selectedText = selection.toString();
```

## Related objects

You can call [Window.getSelection()](Web-API-Window-getSelection--952de4a51e.md), which is identical to `window.document.getSelection()`.

It is worth noting that currently `getSelection()` doesn't work on the
content of [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements in Firefox.
[HTMLInputElement.setSelectionRange()](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md) could be used to work around this.

Notice also the difference between _selection_ and _focus_.
[Document.activeElement](Web-API-Document-activeElement--321982e57d.md) returns the focused element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getSelection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/getSelection)
