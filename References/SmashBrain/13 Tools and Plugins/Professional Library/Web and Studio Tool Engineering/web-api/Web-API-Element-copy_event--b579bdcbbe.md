---
title: 'MDN — Element: copy event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/copy_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 21fe1edc58d6c3f7f5d4b7772636aef4b4b68b88cf97a813f2a0963803408e05
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — Element: copy event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [DataTransfer: setData() method](Web-API-DataTransfer-setData--e26616ba92.md) · [Document](Web-API-Document--50ea3a2869.md) · [DOM events](Web-API-Document_Object_Model-Events--0f770d0111.md) · [Element: cut event](Web-API-Element-cut_event--3d7cac706c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/copy_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/copy_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/copy_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.copy_event`

## Reference text

The **`copy`** event of the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) fires when the user initiates a copy action through the browser's user interface.

The event's default action is to copy the selection (if any) to the clipboard.

A handler for this event can _modify_ the clipboard contents by calling [setData(format, data)](Web-API-DataTransfer-setData--e26616ba92.md) on the event's [ClipboardEvent.clipboardData](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent/clipboardData) property, and canceling the event's default action using [event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md).

However, the handler cannot _read_ the clipboard data.

It's possible to construct and dispatch a [synthetic](Web-API-Document_Object_Model-Events--0f770d0111.md) `copy` event, but this will not affect the system clipboard.

This event [bubbles](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) up the DOM tree, eventually to [Document](Web-API-Document--50ea3a2869.md) and [Window](Web-API-Window--0813be973f.md), is [cancelable](Web-API-Event-cancelable--d4f5d465e5.md) and is [composed](Web-API-Event-composed--ccdec89d25.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("copy", (event) => { })

oncopy = (event) => { }
```

## Event type

A [ClipboardEvent](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/copy_event)

## Examples

### Live example

#### HTML

```html
<div class="source" contenteditable="true">Copy text from this box.</div>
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

source.addEventListener("copy", (event) => {
  const selection = document.getSelection();
  event.clipboardData.setData("text/plain", selection.toString().toUpperCase());
  event.preventDefault();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/copy_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/copy_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/copy_event)

## See also

- [cut](Web-API-Element-cut_event--3d7cac706c.md) event
- [paste](Web-API-Element-paste_event--3cf3d98454.md) event
