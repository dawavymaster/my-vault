---
title: 'MDN — EditContext: updateCharacterBounds() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateCharacterBounds
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba511d5d686dfc6d204152faa7bcf3dc3dd0bae7c764c32e1b255164a05a32ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 375
upstream_status:
- experimental
---

# MDN — EditContext: updateCharacterBounds() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [EditContext: characterboundsupdate event](Web-API-EditContext-characterboundsupdate_event--2c4405704f.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateCharacterBounds) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/updatecharacterbounds/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/editcontext/updatecharacterbounds/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.EditContext.updateCharacterBounds`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateCharacterBounds)

The **`EditContext.updateCharacterBounds()`** method of the [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface should be called as response to a [characterboundsupdate](Web-API-EditContext-characterboundsupdate_event--2c4405704f.md) event to inform the operating system about the position and size of the characters in the `EditContext` object.

The `characterboundsupdate` event is the only time you need to call the `updateCharacterBounds()` method.

The character bounds information is then used by the operating system to correctly position the [Input Method Editor](https://developer.mozilla.org/en-US/docs/Glossary/Input%20Method%20Editor) (IME) window when needed. This is especially important in situations where the operating system can't automatically detect the position and size of the characters, such as when rendering text in a `<canvas>` element.

## Syntax

```js-nolint
updateCharacterBounds(rangeStart, characterBounds)
```

### Parameters

- `rangeStart`
  - : A number representing the start of the range of text for which character bounds are provided.
- `characterBounds`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) containing [DOMRect](Web-API-DOMRect--644afed58e.md) objects representing the character bounds.

### Return value

None (`undefined`).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the method is called with less than two arguments, or if the first argument is not a number or the second argument is not an iterable (like an array).

## Usage notes

### Avoid sudden jumps in the IME window position

Calculating the character bounds and calling `updateCharacterBounds` synchronously, within the `characterboundsupdate` event ensures that the operating system has the information it needs when it displays the IME window. If you don't call `updateCharacterBounds()` synchronously within the event handler, users may observe the IME window being displayed in the wrong position before being moved to the correct position.

### Which characters to include

The `updateCharacterBounds()` method should only be called when the operating system indicates that it requires the information, and only for the characters that are included in the current IME composition.

The event object passed to the `characterboundsupdate` event handler contains a `rangeStart` and `rangeEnd` properties that indicate the range of characters that are currently being composed. The `updateCharacterBounds()` method should only be called for the characters in this range.

## Examples

### Updating the character bounds when needed

This example shows how to use the `updateCharacterBounds` method to update the character bounds in the `EditContext` of a `<canvas>` element when the operating system indicates that it requires the information. Note that the `characterboundsupdate` event listener callback in this example is only called when using an IME window, or other platform-specific editing UI surfaces, to compose text.

```html
<canvas id="editor-canvas"></canvas>
```

```js
const FONT_SIZE = 40;
const FONT = `${FONT_SIZE}px Arial`;

const canvas = document.getElementById("editor-canvas");
const ctx = canvas.getContext("2d");
ctx.font = FONT;

const editContext = new EditContext();
canvas.editContext = editContext;

function computeCharacterBound(offset) {
  // Measure the width from the start of the text to the character.
  const widthBeforeChar = ctx.measureText(
    editContext.text.substring(0, offset),
  ).width;

  // Measure the character width.
  const charWidth = ctx.measureText(editContext.text[offset]).width;

  const charX = canvas.offsetLeft + widthBeforeChar;
  const charY = canvas.offsetTop;

  // Return a DOMRect representing the character bounds.
  return DOMRect.fromRect({
    x: charX,
    y: charY - FONT_SIZE,
    width: charWidth,
    height: FONT_SIZE,
  });
}

editContext.addEventListener("characterboundsupdate", (e) => {
  const charBounds = [];
  for (let offset = e.rangeStart; offset < e.rangeEnd; offset++) {
    charBounds.push(computeCharacterBound(offset));
  }

  editContext.updateCharacterBounds(e.rangeStart, charBounds);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateCharacterBounds)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EditContext/updateCharacterBounds)

## See also

- The [EditContext](Web-API-EditContext--f8c8ebdf32.md) interface it belongs to.
