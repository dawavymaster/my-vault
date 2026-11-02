---
title: 'MDN — EditContext: updateText() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e55b73785f7a9bce0f60b8a51b4cbe3a9f73e577d2860048f291ffa4fe3c3b67
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
upstream_status:
- experimental
---

# MDN — EditContext: updateText() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Clipboard: readText() method](Web-API-Clipboard-readText--9610ab128f.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/updatetext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/updatetext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.EditContext.updateText`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateText)

The **`updateText()`** method of the [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface updates the internal text content of an `EditContext` object.

This method doesn't need to be used when the user types text in the associated element. The `EditContext` object will automatically update its internal text content, and will fire [textupdate](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/textupdate_event) events as needed.

This method can, however, be used when the user interacts with the text content in other ways, such as when pasting text from the clipboard.

## Syntax

```js-nolint
updateText(rangeStart, rangeEnd, text)
```

### Parameters

- `rangeStart`
  - : A number representing the start of the range of text to replace.
- `rangeEnd`
  - : A number representing the end of the range of text to replace.
- `text`
  - : A string representing the new text content.

### Return value

None (`undefined`).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the method is called with less than three arguments.

## Examples

### Updating the editor when the user pastes text in it

This example shows how to use the `updateText` method to update the text content in the `EditContext` of a `<canvas>` element when the user presses the <kbd>Ctrl</kbd>/<kbd>Cmd</kbd> + <kbd>V</kbd> shortcut to paste some text.

The example also uses the [Clipboard.readText()](Web-API-Clipboard-readText--9610ab128f.md) method to read the text from the clipboard.

```html
<canvas id="editor-canvas"></canvas>
```

```js
const canvas = document.getElementById("editor-canvas");
const ctx = canvas.getContext("2d");

const editContext = new EditContext();
canvas.editContext = editContext;

function render() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillText(editContext.text, 0, 40);
}

editContext.addEventListener("textupdate", (e) => {
  render();
});

canvas.addEventListener("keydown", async (e) => {
  if (e.key === "v" && (e.ctrlKey || e.metaKey)) {
    const pastedText = await navigator.clipboard.readText();
    console.log(
      `The user pasted the text: ${pastedText}. Updating the EditContext text.`,
    );

    editContext.updateText(
      editContext.selectionStart,
      editContext.selectionEnd,
      pastedText,
    );

    editContext.updateSelection(
      editContext.selectionStart + pastedText.length,
      editContext.selectionStart + pastedText.length,
    );

    render();
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateText)

## See also

- The [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface it belongs to.
