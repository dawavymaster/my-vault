---
title: 'MDN — Window: getSelection() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/getSelection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3119e8a30181925130cbfd6336ea5768d6e593573f54e590db9938308739591
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — Window: getSelection() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: activeElement property](Web-API-Document-activeElement--321982e57d.md) · [Document: getSelection() method](Web-API-Document-getSelection--7825ddf773.md) · [HTMLInputElement: setSelectionRange() method](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md) · [Range](Web-API-Range--ab92e795b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/getSelection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/getselection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/getselection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.getSelection`

## Reference text

The **`getSelection()`** method of the [Window](Web-API-Window--0813be973f.md) interface returns the [Selection](Web-API-Selection--72c9e5cc5c.md) object associated with the window's [document](Web-API-Document--50ea3a2869.md), representing the range of text selected by the user or the current position of the caret.

## Syntax

```js-nolint
getSelection()
```

### Parameters

None.

### Return value

A [Selection](Web-API-Selection--72c9e5cc5c.md) object, or `null` if the associated document has no [browsing context](../glossary/Glossary-Browsing_context--2d5f0d7ec9.md) (for example, the window is an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) that is not attached to a document).

When called on an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) that is not displayed (e.g., where `display: none` is set) Firefox returns `null`, whereas other browsers returns a [Selection](Web-API-Selection--72c9e5cc5c.md) object with [Selection.type](https://developer.mozilla.org/en-US/docs/Web/API/Selection/type) set to `None`.

## Examples

```js
function foo() {
  const selObj = window.getSelection();
  alert(selObj);
  const selRange = selObj.getRangeAt(0);
  // do stuff with the range
}
```

## Notes

### String representation of the Selection object

In JavaScript, when an object is passed to a function expecting a string (like [window.alert()](Web-API-Window-alert--b0356be752.md) or [document.write()](https://developer.mozilla.org/en-US/docs/Web/API/document/write)), the object's [toString()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) method is called and the returned value is passed to the function.
This can make the object appear to be a string when used with other functions when it is really an object with properties and methods.

In the above example, `selObj.toString()` is automatically called when it is
passed to [window.alert()](Web-API-Window-alert--b0356be752.md). However, attempting to use a JavaScript [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) property
or method such as
[`length`](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-length--2a66ee5244.md)
or
[`substr`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/substr)
directly on a [Selection](Web-API-Selection--72c9e5cc5c.md) object will result in an error if it does not
have that property or method and may return unexpected results if it does. To use a
`Selection` object as a string, call its `toString()` method
directly:

```js
const selectedText = selObj.toString();
```

- `selObj` is a `Selection` object.
- `selectedText` is a string (Selected text).

### Related objects

You can call [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md), which works identically to
`Window.getSelection()`.

It is worth noting that currently `getSelection()` doesn't work on the
content of [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements in Firefox
and Edge (Legacy). [HTMLInputElement.setSelectionRange()](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md)
or the `selectionStart` and `selectionEnd` properties could be
used to work around this.

Notice also the difference between _selection_ and _focus_.
[Document.activeElement](Web-API-Document-activeElement--321982e57d.md) returns the focused element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/getSelection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/getSelection)

## See also

- [Selection API](Web-API-Selection--72c9e5cc5c.md)
- [Selection](Web-API-Selection--72c9e5cc5c.md)
- [Range](Web-API-Range--ab92e795b9.md)
- [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md)
- [HTMLInputElement.setSelectionRange()](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md)
