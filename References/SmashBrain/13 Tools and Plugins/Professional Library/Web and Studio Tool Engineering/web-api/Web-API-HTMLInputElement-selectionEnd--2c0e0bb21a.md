---
title: 'MDN — HTMLInputElement: selectionEnd property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionEnd
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5824abefa837987a22f2f34264677d14d53f2371e200a26e876ffb6d211b35ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — HTMLInputElement: selectionEnd property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: selectionDirection property](Web-API-HTMLInputElement-selectionDirection--e99af37dd6.md) · [HTMLInputElement: selectionStart property](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md) · [HTMLInputElement: selectionchange event](Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md) · [HTMLInputElement: setRangeText() method](Web-API-HTMLInputElement-setRangeText--e88af7a9b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionEnd) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/selectionend/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/selectionend/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.selectionEnd`

## Reference text

The **`selectionEnd`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface specifies the end position of the current text selection in an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.

## Value

A non-negative number.

## Description

The `selectionEnd` property is a number representing the zero-based index of the character immediately following the last selected character in a text `<input>`. The property can be used to retrieve or set the end position.

When nothing is selected, the value of both [selectionStart](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md) and `selectionEnd` is the position of the cursor (caret) inside the `<input>` element.

Setting `selectionEnd` to a value less than the current value of `selectionStart` updates both properties to the new value. Values greater than the length of the input's value are treated as the end of the value.

The `selectionEnd` property applies only to inputs of types `text`, `search`, `url`, `tel`, and `password`. On other input types, reading the property returns `null`, and setting it throws an `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

The property value can be retrieved and set without the `<input>` having focus, but the element must have focus for the [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) pseudo-element to match the selected text.

Setting `selectionEnd` to a new value fires the [selectionchange](Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md) and [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select_event) events.

## Examples

### Basic usage

This example reports the selected text and its start and end positions. Select some text in the input, and then click the button.

### HTML

```html
<label for="text-box">Select some text:</label>
<input id="text-box" type="text" value="The quick brown fox." />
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionEnd)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionEnd)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionEnd)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)
- [HTMLInputElement.selectionStart](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md)
- [HTMLInputElement.selectionDirection](Web-API-HTMLInputElement-selectionDirection--e99af37dd6.md)
- [selectionchange](Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md) event
- [HTMLInputElement.select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select)
- [HTMLInputElement.setSelectionRange()](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md)
- [HTMLInputElement.setRangeText()](Web-API-HTMLInputElement-setRangeText--e88af7a9b3.md)
- [HTMLTextAreaElement.selectionEnd](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md)
- [Selection](Web-API-Selection--72c9e5cc5c.md)
- [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) pseudo-element
