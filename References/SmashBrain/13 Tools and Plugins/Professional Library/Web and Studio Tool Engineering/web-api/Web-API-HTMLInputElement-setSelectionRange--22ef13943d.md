---
title: 'MDN — HTMLInputElement: setSelectionRange() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setSelectionRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f70f6bd8e08aa00208bed1970c00d731b6f70027146f21da1ec529b7c69c5478
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 413
---

# MDN — HTMLInputElement: setSelectionRange() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: selectionDirection property](Web-API-HTMLInputElement-selectionDirection--e99af37dd6.md) · [HTMLInputElement: selectionEnd property](Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md) · [HTMLInputElement: selectionStart property](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md) · [Selection](Web-API-Selection--72c9e5cc5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setSelectionRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/setselectionrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/setselectionrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLInputElement.setSelectionRange`

## Reference text

The **`HTMLInputElement.setSelectionRange()`** method sets the start and end positions of the current text selection in an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element. This updates the selection state immediately, though the visual highlight only appears when the element is focused.

Optionally, you can specify the direction in which selection should be considered to have occurred. This lets you indicate, for example, that the selection was set by the user clicking and dragging from the end of the selected text toward the beginning.

This method updates the [HTMLInputElement.selectionStart](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md), [HTMLInputElement.selectionEnd](Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md), and [HTMLInputElement.selectionDirection](Web-API-HTMLInputElement-selectionDirection--e99af37dd6.md) properties in one call, regardless of whether the element is focused. The visual selection highlight will only appear when the element has focus.

The element must be of one of the following input types: [`password`](../web-html/Web-HTML-Reference-Elements-input-password--27217395f4.md), [`search`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), [`tel`](../web-html/Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), [`text`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), or [`url`](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md). Otherwise the browser throws an `InvalidStateError` exception.

If you wish to select **all** text of an input element, you can use the [HTMLInputElement.select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select) method instead.

## Syntax

```js-nolint
setSelectionRange(selectionStart, selectionEnd)
setSelectionRange(selectionStart, selectionEnd, selectionDirection)
```

### Parameters

- `selectionStart`
  - : The 0-based index of the first selected character. An index greater than the length
    of the element's value is treated as pointing to the end of the value.
- `selectionEnd`
  - : The 0-based index of the character _after_ the last selected character. An
    index greater than the length of the element's value is treated as pointing to the end
    of the value. If `selectionEnd` is less than `selectionStart`, then both are treated as the value of `selectionEnd`.

- `selectionDirection` *[optional]*
  - : A string indicating the direction in which the selection is considered to have been
    performed. Possible values:
    - `"forward"`
    - `"backward"`
    - `"none"` if the direction is unknown or irrelevant. Default value.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the element is not one of the following input types: [`password`](../web-html/Web-HTML-Reference-Elements-input-password--27217395f4.md), [`search`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), [`tel`](../web-html/Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), [`text`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), or [`url`](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md).

## Examples

Click the button in this example to select the third, fourth, and fifth characters in
the text box ("zil" in the word "Mozilla").

### HTML

```html
<input type="text" id="text-box" size="20" value="Mozilla" />
<button>Select text</button>
```

### JavaScript

```js
function selectText() {
  const input = document.getElementById("text-box");
  input.focus();
  input.setSelectionRange(2, 5);
}

document.querySelector("button").addEventListener("click", selectText);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setSelectionRange)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setSelectionRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setSelectionRange)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
- [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)
- [Selection](Web-API-Selection--72c9e5cc5c.md)
