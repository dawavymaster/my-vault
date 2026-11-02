---
title: 'MDN — Document: activeElement property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/activeElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c8b9ca0f7502fb01562d5f07800dbc32d9d8547db6286bd1560f8796753f26b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — Document: activeElement property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: hasFocus() method](Web-API-Document-hasFocus--15352906ed.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: keydown event](Web-API-Element-keydown_event--7523c4fd47.md) · [Element: keyup event](Web-API-Element-keyup_event--239c5a6572.md) · [Window: getSelection() method](Web-API-Window-getSelection--952de4a51e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/activeelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/activeelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.activeElement`

## Reference text

The **`activeElement`** read-only property of the [Document](Web-API-Document--50ea3a2869.md) interface returns the [Element](Web-API-Element--269bf6482f.md) within the DOM that is receiving keyboard events such as [keydown](Web-API-Element-keydown_event--7523c4fd47.md) and [keyup](Web-API-Element-keyup_event--239c5a6572.md). This is usually analogous to the focused element.

Which elements are focusable varies depending on the platform and the browser's current configuration. For example, on Safari, following the behavior of macOS, elements that aren't text input elements are not focusable by default, unless the "Full Keyboard Access" setting is enabled in System Settings.

Typically a user can press the <kbd>Tab</kbd> key to move the focus around the page among focusable elements, and use keyboard gestures such as <kbd>Space</kbd> or <kbd>Enter</kbd> to simulate clicks on the focused element.

> [!NOTE]
> Focus (which element is receiving user input events) is not the same thing as selection (the currently highlighted part of the document). You can get the current selection using [window.getSelection()](Web-API-Window-getSelection--952de4a51e.md).

## Value

The deepest [Element](Web-API-Element--269bf6482f.md) which currently has focus.

- If the focused element is within a shadow tree within the current document (for example, the focused element is inside an `iframe`, and the invoking `document` contains that iframe), then this will be the root element of that tree (in this example, that `iframe`).
- If the focused element is within a document tree that's not descended from the current document (for example, the focused element is in the main document, and the invoking `document` is an embedded iframe), then this will be `null`.
- If there's no focused element, this is the [Document.body](https://developer.mozilla.org/en-US/docs/Web/API/Document/body) or [Document.documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement).

## Examples

### HTML

```html
<p>Select some text from one of the text areas below:</p>

<form>
  <textarea name="ta-example-one" id="ta-example-one" rows="7" cols="40">
This is Text Area One. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec tincidunt, lorem a porttitor molestie, odio nibh iaculis libero, et accumsan nunc orci eu dui.</textarea>
  <textarea name="ta-example-two" id="ta-example-two" rows="7" cols="40">
This is Text Area Two. Fusce ullamcorper, nisl ac porttitor adipiscing, urna orci egestas libero, ut accumsan orci lacus laoreet diam. Morbi sed euismod diam.</textarea>
</form>

<p>Active element ID: <em id="output-element"></em></p>
<p>Selected text: <em id="output-text"></em></p>
```

### JavaScript

```js
function onMouseUp(e) {
  const activeTextarea = document.activeElement;
  const selection = activeTextarea.value.substring(
    activeTextarea.selectionStart,
    activeTextarea.selectionEnd,
  );

  const outputElement = document.getElementById("output-element");
  const outputText = document.getElementById("output-text");
  outputElement.textContent = activeTextarea.id;
  outputText.textContent = selection;
}

const textarea1 = document.getElementById("ta-example-one");
const textarea2 = document.getElementById("ta-example-two");
textarea1.addEventListener("mouseup", onMouseUp);
textarea2.addEventListener("mouseup", onMouseUp);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeElement)

## See also

- [Document.hasFocus](Web-API-Document-hasFocus--15352906ed.md)
