---
title: 'MDN — Document: selectionchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/selectionchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55b872e9715138b7c495c11ea76c98ec684c6d704a7b350b5960d585c20e6517
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — Document: selectionchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: getSelection() method](Web-API-Document-getSelection--7825ddf773.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement: focus() method](Web-API-HTMLElement-focus--c4cbbd2780.md) · [HTMLInputElement: selectionchange event](Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/selectionchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/selectionchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/selectionchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Document.selectionchange_event`

## Reference text

The browser fires the **`selectionchange`** event of the [Selection API](Web-API-Selection--72c9e5cc5c.md) when the current [Selection](Web-API-Selection--72c9e5cc5c.md) of a [Document](Web-API-Document--50ea3a2869.md) changes. A document selection represents either a range of selected content across DOM nodes or a collapsed caret position.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("selectionchange", (event) => {})

onselectionchange = (event) => {}
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Description

The `Document` object `selectionchange` event is fired when:

- A user or script creates or clears a selection.
- The start or end boundary point of a selected range moves.
- A selected range changes completely.
- A selection collapses to a single caret position.

The event object itself does not contain the updated selection details. You can retrieve the current selection by calling [document.getSelection()](Web-API-Document-getSelection--7825ddf773.md) within your event listener.

> [!NOTE]
> When you change the selection programmatically, for example by calling [Selection.collapse()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/collapse), the selection updates immediately, but the `selectionchange` event is queued as a task. Its listeners run later, after the current script finishes executing. This contrasts with events such as `focus` and `click`, whose listeners run synchronously when triggered by [focus()](Web-API-HTMLElement-focus--c4cbbd2780.md) and [click()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/click), respectively.

This event differs significantly from the `selectionchange` event fired on [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) text controls:

- Document selections use DOM node positions and require [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md) for inspection. Text inputs maintain independent selections within their internal text values, using character offsets inspected via `selectionStart`, `selectionEnd`, and `selectionDirection`.
- The document-level `selectionchange` event fires directly on the [Document](Web-API-Document--50ea3a2869.md) and does not bubble. The text input `selectionchange` event fires on the input/textarea element and bubbles up the DOM tree.

See the [selectionchange](Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md) event of `HTMLInputElement` and the [selectionchange](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) event of `HTMLTextAreaElement` for more details of the text input events.

## Examples

### Basic usage

```js
// addEventListener version
document.addEventListener("selectionchange", () => {
  console.log(document.getSelection());
});

// onselectionchange version
document.onselectionchange = () => {
  console.log(document.getSelection());
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/selectionchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/selectionchange_event)

## See also

- [selectstart](https://developer.mozilla.org/en-US/docs/Web/API/Node/selectstart_event)
- [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md)
- [Selection](Web-API-Selection--72c9e5cc5c.md)
