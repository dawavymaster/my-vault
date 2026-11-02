---
title: 'MDN — HTMLInputElement: selectionDirection property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionDirection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9d67808fa46f91de76ed981f28d607ac6dda7dc15f129327f8e2c1a2f1ba448a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — HTMLInputElement: selectionDirection property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: selectionEnd property](Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md) · [HTMLInputElement: selectionStart property](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md) · [HTMLInputElement: setSelectionRange() method](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionDirection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/selectiondirection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/selectiondirection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.selectionDirection`

## Reference text

The **`selectionDirection`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface is a string that indicates the direction in which the user is selecting the text.

## Value

A string. It can have one of the following values:

- `forward`
  - : The user is extending the selection towards the end of the input text.
- `backward`
  - : The user is extending the selection towards the start of the input text.
- `none`
  - : The user is not extending the selection.

> [!NOTE]
> On Windows, the direction indicates the position of the caret relative to the selection: a "forward" selection has the caret at the end of the selection and a "backward" selection has the caret at the start of the selection. Windows has no "none" direction.

> [!NOTE]
> On Mac, the direction indicates which end of the selection is affected when the user adjusts the size of the selection using the arrow keys with the Shift modifier: the "forward" direction means the end of the selection is modified, and the "backward" direction means the start of the selection is modified. The "none" direction is the default on Mac, it indicates that no particular direction has yet been selected. The user sets the direction implicitly when first adjusting the selection, based on which directional arrow key was used.

## Examples

### HTML

```html
<label for="selectionDirection">selectionDirection property</label>
<input type="text" id="selectionDirection" value="MDN" />
<p id="direction"></p>
```

### JavaScript

```js
const textSelectionDirection = document.querySelector("#selectionDirection");
const pConsole = document.querySelector("#direction");
pConsole.textContent = `Selection direction : ${textSelectionDirection.selectionDirection}`;
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionDirection)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionDirection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/selectionDirection)

## See also

- [HTMLTextAreaElement.selectionDirection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionDirection) property
- [HTMLInputElement.selectionStart](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md) property
- [HTMLInputElement.selectionEnd](Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md) property
- [HTMLInputElement.setSelectionRange](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md) method
