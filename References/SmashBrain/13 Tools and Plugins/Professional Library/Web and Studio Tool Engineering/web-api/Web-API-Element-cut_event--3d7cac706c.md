---
title: 'MDN — Element: cut event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/cut_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6af1398c0178157679b6698ef7dac51e5fe1aa18a30200e8ab8cd286b2622cb8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
---

# MDN — Element: cut event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [DataTransfer: setData() method](Web-API-DataTransfer-setData--e26616ba92.md) · [Document](Web-API-Document--50ea3a2869.md) · [DOM events](Web-API-Document_Object_Model-Events--0f770d0111.md) · [Element: copy event](Web-API-Element-copy_event--b579bdcbbe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/cut_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/cut_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/cut_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.cut_event`

## Reference text

The **`cut`** event of the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) is fired when the user has initiated a "cut" action through the browser's user interface.

If the user attempts a cut action on uneditable content, the `cut` event still fires but the event object contains no data.

The event's default action is to copy the current selection (if any) to the system clipboard and remove it from the document.

A handler for this event can _modify_ the clipboard contents by calling [setData(format, data)](Web-API-DataTransfer-setData--e26616ba92.md) on the event's [ClipboardEvent.clipboardData](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent/clipboardData) property, and canceling the default action using [event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md).

Note though that canceling the default action will also prevent the document from being updated. So an event handler which wants to emulate the default action for "cut" while modifying the clipboard must also manually remove the selection from the document.

The handler cannot _read_ the clipboard data.

It's possible to construct and dispatch a [synthetic](Web-API-Document_Object_Model-Events--0f770d0111.md) `cut` event, but this will not affect the system clipboard or the document's contents.

This event [bubbles](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) up the DOM tree, eventually to [Document](Web-API-Document--50ea3a2869.md) and [Window](Web-API-Window--0813be973f.md), is [cancelable](Web-API-Event-cancelable--d4f5d465e5.md) and is [composed](Web-API-Event-composed--ccdec89d25.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("cut", (event) => { })

oncut = (event) => { }
```

## Event type

A [ClipboardEvent](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/cut_event)

## Examples

### Live example

#### HTML

```html
<div class="source" contenteditable="true">Cut text from this box.</div>
<div class="target" contenteditable="true">And paste it into this one.</div>
```

```css hidden
div.source,
div.target {
  border: 1px solid gray;
  margin: 0.5rem;
  padding: 0.5rem;
  height: 1rem;
  background-color: #e9eef1;
}
```

#### JavaScript

```js
const source = document.querySelector("div.source");

source.addEventListener("cut", (event) => {
  const selection = document.getSelection();
  event.clipboardData.setData("text/plain", selection.toString().toUpperCase());
  selection.deleteFromDocument();
  event.preventDefault();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/cut_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/cut_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/cut_event)

## See also

- [copy](Web-API-Element-copy_event--b579bdcbbe.md) event
- [paste](Web-API-Element-paste_event--3cf3d98454.md) event
