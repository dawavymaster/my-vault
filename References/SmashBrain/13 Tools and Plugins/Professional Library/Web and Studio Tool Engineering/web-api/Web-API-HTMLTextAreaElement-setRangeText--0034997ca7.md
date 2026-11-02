---
title: 'MDN — HTMLTextAreaElement: setRangeText() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setRangeText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f80ae344d6cebfb454b92e45b0149170fccee035a6583b19d2666c813d4711e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — HTMLTextAreaElement: setRangeText() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [HTMLTextAreaElement: selectionEnd property](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md) · [HTMLTextAreaElement: selectionStart property](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md) · [HTMLTextAreaElement: selectionchange event](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) · [HTMLTextAreaElement: setSelectionRange() method](Web-API-HTMLTextAreaElement-setSelectionRange--4a0525a15e.md) · [Selection](Web-API-Selection--72c9e5cc5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setRangeText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/setrangetext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/setrangetext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLTextAreaElement.setRangeText`

## Reference text

The **`setRangeText()`** method of the [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) interface replaces a
range of text in a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element with new text passed as the argument.

Additional optional parameters include the start of the section of text to change, the end of the section, and a keyword defining what part of the `<textarea>` should be selected after the text is updated. If the `startSelection` and `endSelection` arguments are not provided, the range is assumed to be the selection.

The final argument determines how the selection will be set after the text has been replaced. The possible values are `"select"`, which selects the newly inserted text, `"start"`, which moves the selection to just before the inserted text, `"end"`, which moves the selection to just after the inserted text, or the default, `"preserve"`, which tries to preserve the selection.

In addition, the [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select_event) and [selectionchange](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) events are fired.

## Syntax

```js-nolint
setRangeText(replacement)
setRangeText(replacement, startSelection)
setRangeText(replacement, startSelection, endSelection)
setRangeText(replacement, startSelection, endSelection, selectMode)
```

### Parameters

- `replacement`
  - : The string to insert.
- [selectionStart](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md) *[optional]*
  - : The index of the first selected character. An index greater than the length
    of the element's value is treated as pointing to the end of the value.
- [selectionEnd](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md) *[optional]*
  - : The index of the character _after_ the last selected character. An
    index greater than the length of the element's value is treated as pointing to the end
    of the value. If `selectionEnd` is less than `selectionStart`, then both are treated as the value of `selectionEnd`.
- `selectMode` *[optional]*
  - : A keyword, either `select`, `start`, `end`, or the default `preserve`, defining how the selection should be set after the text has been replaced.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

Click the button in this example to replace part of the text in the text box. The newly
inserted text will be highlighted (selected) afterwards.

### HTML

```html
<label for="ta">Example text input:</label>
<textarea id="ta">
  This text has NOT been updated.
</textarea>
<button id="btn">Update text</button>
```

### JavaScript

```js
const btn = document.getElementById("btn");

btn.addEventListener("click", () => {
  changeText();
});

function changeText() {
  const textarea = document.getElementById("ta");
  textarea.focus();
  textarea.setRangeText("ALREADY", 14, 17, "select");
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setRangeText)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setRangeText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setRangeText)

## See also

- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md)
- [HTMLTextAreaElement.select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select)
- [HTMLTextAreaElement.setSelectionRange()](Web-API-HTMLTextAreaElement-setSelectionRange--4a0525a15e.md)
- [HTMLTextAreaElement.textLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/textLength)
- [Selection](Web-API-Selection--72c9e5cc5c.md)
- [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) pseudo-element
