---
title: 'MDN — HTMLTextAreaElement: setSelectionRange() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setSelectionRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da97dda4aeed6023e6fbd27d5852af4529264cb1b64a85913e607f5a268c1ae1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — HTMLTextAreaElement: setSelectionRange() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [HTMLTextAreaElement: selectionEnd property](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md) · [HTMLTextAreaElement: selectionStart property](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md) · [HTMLTextAreaElement: selectionchange event](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) · [Selection](Web-API-Selection--72c9e5cc5c.md) · [`::selection` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setSelectionRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/setselectionrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/setselectionrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLTextAreaElement.setSelectionRange`

## Reference text

The **`setSelectionRange()`** method of the [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) interface sets the start and end positions of the current text selection, and optionally the direction, in a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element. This updates the selection state immediately, though the visual highlight only appears when the element is focused. The direction indicates the in which selection should be considered to have occurred; for example, that the selection was set by the user clicking and dragging from the end of the selected text toward the beginning. In addition, the [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select_event) and [selectionchange](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) events are fired.

This method updates the [HTMLTextAreaElement.selectionStart](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md), [HTMLTextAreaElement.selectionEnd](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md), and [HTMLTextAreaElement.selectionDirection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionDirection) properties immediately, regardless of focus state. The visual selection highlight requires the element to be focused.

> [!NOTE]
> While `setSelectionRange()` updates the selection properties immediately, the visual selection highlight only appears when the `<textarea>` is focused. Focusing the element will also fire a `selectionchange` event.

To select **all** of the text of an `<textarea>` element, use the [HTMLTextAreaElement.select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select) method.

## Syntax

```js-nolint
setSelectionRange(selectionStart, selectionEnd)
setSelectionRange(selectionStart, selectionEnd, selectionDirection)
```

### Parameters

- `selectionStart`
  - : The index of the first selected character. An index greater than the length of the element's value is treated as pointing to the end of the value. See the [selectionStart](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md) property for more information.
- `selectionEnd`
  - : The index of the character _after_ the last selected character. An index greater than the length of the element's value is treated as pointing to the end of the value. If `selectionEnd` is less than `selectionStart`, then both are treated as the value of `selectionEnd`. See the [selectionEnd](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md) property for more information.
- `selectionDirection` *[optional]*
  - : The keyword `"forward"`, `"backward"`, or the default `"none"` — indicating the direction in which the selection is considered to have been performed. See the [selectionDirection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionDirection) property for more information.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
const textarea = document.getElementById("text-box");
const chars = textarea.textLength;
// if the value is more than 10 characters long
if (chars > 10) {
  // Element must be focused to select a range of text within it
  textarea.focus();
  // select the text between the fifth character from the start and
  // the fifth character from the end
  textarea.setSelectionRange(5, chars - 5);
} else {
  // otherwise select all the text
  textarea.select();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setSelectionRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setSelectionRange)

## See also

- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md)
- [HTMLTextAreaElement.select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select)
- [HTMLTextAreaElement.textLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/textLength)
- [Selection](Web-API-Selection--72c9e5cc5c.md)
- [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) pseudo-element
