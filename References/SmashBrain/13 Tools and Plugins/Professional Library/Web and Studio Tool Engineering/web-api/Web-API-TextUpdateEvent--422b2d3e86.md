---
title: MDN — TextUpdateEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c461593dab645a8135190312d6ea6ade24bc3a3d8648c43c79e13d17c17066d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
upstream_status:
- experimental
---

# MDN — TextUpdateEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EditContext](Web-API-EditContext--f8c8ebdf32.md) · [Event](Web-API-Event--dafe6b375e.md) · [TextUpdateEvent: TextUpdateEvent() constructor](Web-API-TextUpdateEvent-TextUpdateEvent--961e698ed3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textupdateevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textupdateevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TextUpdateEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent)

The **`TextUpdateEvent`** interface is a [DOM event](Web-API-Event--dafe6b375e.md) that represents a text or selection update in an editable text region that's attached to an [EditContext](Web-API-EditContext--f8c8ebdf32.md) instance.

This interface inherits properties from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent)

## Constructor

- [TextUpdateEvent()](Web-API-TextUpdateEvent-TextUpdateEvent--961e698ed3.md) *[experimental]*
  - : Creates a new `TextUpdateEvent` object.

## Instance properties

- [TextUpdateEvent.updateRangeStart](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/updateRangeStart) *[read-only]* *[experimental]*
  - : Returns the index of the first character in the range of text that was updated.
- [TextUpdateEvent.updateRangeEnd](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/updateRangeEnd) *[read-only]* *[experimental]*
  - : Returns the index of the last character in the range of text that was updated.
- [TextUpdateEvent.text](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/text) *[read-only]* *[experimental]*
  - : Returns the text that was inserted in the updated range.
- [TextUpdateEvent.selectionStart](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/selectionStart) *[read-only]* *[experimental]*
  - : Returns the index of the first character in the new selection range, after the update.
- [TextUpdateEvent.selectionEnd](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/selectionEnd) *[read-only]* *[experimental]*
  - : Returns the index of the last character in the new selection range, after the update.

## Examples

### Rendering the updated text in an editable canvas

In the following example, the EditContext API is used to render editable text in a `<canvas>` element, and the `textupdate` event is used to render the text when the user is typing.

```html
<canvas id="editor-canvas"></canvas>
```

```js
const canvas = document.getElementById("editor-canvas");
const ctx = canvas.getContext("2d");
const editContext = new EditContext();
canvas.editContext = editContext;

function render() {
  // Clear the canvas.
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  // Render the text.
  ctx.fillText(editContext.text, 10, 10);
}

editContext.addEventListener("textupdate", (e) => {
  // Re-render the editor view when the user is entering text.
  render();

  console.log(
    `The user entered ${e.text}. Rendering the entire text: ${editContext.text}`,
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent)
