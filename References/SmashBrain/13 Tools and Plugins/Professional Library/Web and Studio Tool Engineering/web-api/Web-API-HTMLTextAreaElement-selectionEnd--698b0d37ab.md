---
title: 'MDN — HTMLTextAreaElement: selectionEnd property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionEnd
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25356346d4497029d2390eea833a0497164b562d986758fca1bae934cd809bfd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — HTMLTextAreaElement: selectionEnd property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLInputElement: selectionEnd property](Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [HTMLTextAreaElement: selectionStart property](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md) · [HTMLTextAreaElement: selectionchange event](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) · [HTMLTextAreaElement: setRangeText() method](Web-API-HTMLTextAreaElement-setRangeText--0034997ca7.md) · [HTMLTextAreaElement: setSelectionRange() method](Web-API-HTMLTextAreaElement-setSelectionRange--4a0525a15e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionEnd) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/selectionend/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/selectionend/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLTextAreaElement.selectionEnd`

## Reference text

The **`selectionEnd`** property of the [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) interface specifies the end position of the current text selection in a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element.

## Value

A non-negative number.

## Description

The `selectionEnd` property is a number representing the zero-based index of the character immediately following the last selected character in a `<textarea>`. The property can be used to retrieve or set the end position.

When nothing is selected, the value of both [selectionStart](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md) and `selectionEnd` is the position of the cursor (caret) inside the `<textarea>` element.

Setting `selectionEnd` to a value less than the current value of `selectionStart` updates both properties to the new value. Values greater than the [textLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/textLength) are treated as `textLength`.

The property value can be retrieved and set without the `<textarea>` having focus, but the element must have focus for the [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) pseudo-element to match the selected text.

Setting `selectionEnd` to a new value fires the [selectionchange](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) and [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select_event) events.

## Examples

### Basic usage

This example reports the selected text and its start and end positions. Select some text in the textarea, and then click the button.

### HTML

```html
<label for="text-box">Select some text:</label>
<textarea id="text-box" rows="3">The quick brown fox.</textarea>
<button id="show-selection" type="button">Show selection</button>
<p id="output">No selection reported yet.</p>
```

### JavaScript

```js
const textBox = document.querySelector("#text-box");
const output = document.querySelector("#output");

document.querySelector("#show-selection").addEventListener("click", () => {
  const start = textBox.selectionStart;
  const end = textBox.selectionEnd;
  const selectedText = textBox.value.substring(start, end);

  output.textContent = `You selected "${selectedText}" (start: ${start}, end: ${end}).`;
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionEnd)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionEnd)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionEnd)

## See also

- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md)
- [HTMLTextAreaElement.selectionStart](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md)
- [HTMLTextAreaElement.selectionDirection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionDirection)
- [HTMLTextAreaElement.textLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/textLength)
- [selectionchange](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) event
- [HTMLTextAreaElement.select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select)
- [HTMLTextAreaElement.setSelectionRange()](Web-API-HTMLTextAreaElement-setSelectionRange--4a0525a15e.md)
- [HTMLTextAreaElement.setRangeText()](Web-API-HTMLTextAreaElement-setRangeText--0034997ca7.md)
- [HTMLInputElement.selectionEnd](Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md)
- [Selection](Web-API-Selection--72c9e5cc5c.md)
- [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) pseudo-element
