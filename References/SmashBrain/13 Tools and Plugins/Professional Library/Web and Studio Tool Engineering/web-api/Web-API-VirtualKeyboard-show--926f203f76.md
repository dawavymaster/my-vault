---
title: 'MDN — VirtualKeyboard: show() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/show
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 918e6a87eb686ac83025ecdad0b6383e570317e244dbaeac8e893dea9b2e31a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
upstream_status:
- experimental
---

# MDN — VirtualKeyboard: show() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [VirtualKeyboard](Web-API-VirtualKeyboard--50a87a5fe6.md) · [VirtualKeyboard API](Web-API-VirtualKeyboard_API--e8ab2c5381.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<textarea>` HTML textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) · [`contenteditable` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) · [`inputmode` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/show) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/virtualkeyboard/show/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/virtualkeyboard/show/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.VirtualKeyboard.show`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/show)*[secure context required]*

The **`show()`** method of the [VirtualKeyboard](Web-API-VirtualKeyboard--50a87a5fe6.md) interface programmatically shows the on-screen virtual keyboard. This is useful when the page needs to implement its own virtual keyboard logic, especially when using the `virtualkeyboardpolicy` attribute on `contenteditable` elements as explained in [Control the virtual keyboard on `contenteditable` elements](Web-API-VirtualKeyboard_API--e8ab2c5381.md).

This method only works if the currently-focused element is a form control — such as an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element — or if the focused element is [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md), and the currently-focused element's [`virtualKeyboardPolicy`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/virtualkeyboardpolicy) attribute is set to `manual` and [`inputmode`](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) isn't set to `none`.

The `show()` method always returns `undefined` and triggers a [geometrychange](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/geometrychange_event) event.

## Syntax

```js-nolint
show()
```

### Parameters

None.

### Return value

Undefined.

## Example

The code snippet below shows how to use the `virtualkeyboardpolicy` attribute to prevent the browser from showing the virtual keyboard on click or tap. The code also uses the `navigator.virtualKeyboard.show()` and `navigator.virtualKeyboard.hide()` methods to show and hide the virtual keyboard when a button is clicked:

```html
<div contenteditable virtualkeyboardpolicy="manual" id="editor"></div>
<button id="edit-button">Edit</button>
```

```js
if ("virtualKeyboard" in navigator) {
  const editor = document.getElementById("editor");
  const editButton = document.getElementById("edit-button");
  let isEditing = false;

  editButton.addEventListener("click", () => {
    if (isEditing) {
      navigator.virtualKeyboard.hide();
      editButton.textContent = "Edit";
    } else {
      editor.focus();
      navigator.virtualKeyboard.show();
      editButton.textContent = "Save changes";
    }

    isEditing = !isEditing;
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/show)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VirtualKeyboard/show)

## See also

- [The VirtualKeyboard API](Web-API-VirtualKeyboard_API--e8ab2c5381.md)
- [Full control with the VirtualKeyboard API](https://developer.chrome.com/docs/web-platform/virtual-keyboard/)
