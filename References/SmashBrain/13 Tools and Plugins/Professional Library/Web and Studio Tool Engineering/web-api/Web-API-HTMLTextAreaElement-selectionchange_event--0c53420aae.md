---
title: 'MDN — HTMLTextAreaElement: selectionchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0bda2fa1f6ccf1deef5ac219d0e480040197100cb184c29b1d657345620c9571
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — HTMLTextAreaElement: selectionchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: getSelection() method](Web-API-Document-getSelection--7825ddf773.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement: focus() method](Web-API-HTMLElement-focus--c4cbbd2780.md) · [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) · [HTMLTextAreaElement: setSelectionRange() method](Web-API-HTMLTextAreaElement-setSelectionRange--4a0525a15e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/selectionchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/selectionchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLTextAreaElement.selectionchange_event`

## Reference text

The **`selectionchange`** event of the [Selection API](Web-API-Selection--72c9e5cc5c.md) is fired when the text selection within a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element is changed.
This includes both changes in the selected range of characters, or if the caret moves.

This event is not cancelable.

> [!NOTE]
> When you change the selection programmatically, for example by calling [setSelectionRange()](Web-API-HTMLTextAreaElement-setSelectionRange--4a0525a15e.md), the selection updates immediately, but the `selectionchange` event is queued as a task. Its listeners run later, after the current script finishes executing. This contrasts with events such as `focus` and `click`, whose listeners run synchronously when triggered by [focus()](Web-API-HTMLElement-focus--c4cbbd2780.md) and [click()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/click), respectively.

The event is usually processed by adding an event listener on the [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), and in the handler function read by the [HTMLTextAreaElement](Web-API-HTMLTextAreaElement--4cfc5eabc3.md) `selectionStart`, `selectionEnd` and `selectionDirection` properties.

It is also possible to add a listener on the global `onselectionchange` event handler, and within the handler function use [Document.getSelection()](Web-API-Document-getSelection--7825ddf773.md) to get the [Selection](Web-API-Selection--72c9e5cc5c.md). However this is not very useful for getting changes to _text_ selections.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("selectionchange", (event) => { })

onselectionchange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

The example below shows how to get the text selected in a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element.

### HTML

```html
<div>
  Enter and select text here:<br /><textarea
    id="my-text"
    rows="2"
    cols="20"></textarea>
</div>
<div>selectionStart: <span id="start"></span></div>
<div>selectionEnd: <span id="end"></span></div>
<div>selectionDirection: <span id="direction"></span></div>
```

### JavaScript

```js
const myInput = document.getElementById("my-text");

myInput.addEventListener("selectionchange", () => {
  document.getElementById("start").textContent = myInput.selectionStart;
  document.getElementById("end").textContent = myInput.selectionEnd;
  document.getElementById("direction").textContent = myInput.selectionDirection;
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionchange_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionchange_event)
