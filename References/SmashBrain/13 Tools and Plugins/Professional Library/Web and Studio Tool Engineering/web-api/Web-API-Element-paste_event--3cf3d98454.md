---
title: 'MDN — Element: paste event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/paste_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3ab792da7a52be944cafd1798d6c4d43af476e206bca136f0c89bbe25d9f51bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — Element: paste event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [DataTransfer: getData() method](Web-API-DataTransfer-getData--e36582aa7e.md) · [Document](Web-API-Document--50ea3a2869.md) · [DOM events](Web-API-Document_Object_Model-Events--0f770d0111.md) · [Element: copy event](Web-API-Element-copy_event--b579bdcbbe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/paste_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/paste_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/paste_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.paste_event`

## Reference text

The **`paste`** event of the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) is fired when the user has initiated a "paste" action through the browser's user interface.

If the cursor is in an editable context (for example, in a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) or an element with [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set to `true`) then the default action is to insert the contents of the clipboard into the document at the cursor position.

A handler for this event can access the clipboard contents by calling [getData()](Web-API-DataTransfer-getData--e36582aa7e.md) on the event's `clipboardData` property.

To override the default behavior (for example to insert some different data or a transformation of the clipboard contents) an event handler must cancel the default action using [event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md), and then insert its desired data manually.

It's possible to construct and dispatch a [synthetic](Web-API-Document_Object_Model-Events--0f770d0111.md) `paste` event, but this will not affect the document's contents.

This event [bubbles](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) up the DOM tree, eventually to [Document](Web-API-Document--50ea3a2869.md) and [Window](Web-API-Window--0813be973f.md), is [cancelable](Web-API-Event-cancelable--d4f5d465e5.md) and is [composed](Web-API-Event-composed--ccdec89d25.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("paste", (event) => { })

onpaste = (event) => { }
```

## Event type

A [ClipboardEvent](https://developer.mozilla.org/en-US/docs/Web/API/ClipboardEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/paste_event)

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
const target = document.querySelector("div.target");

target.addEventListener("paste", (event) => {
  event.preventDefault();

  let paste = (event.clipboardData || window.clipboardData).getData("text");
  paste = paste.toUpperCase();
  const selection = window.getSelection();
  if (!selection.rangeCount) return;
  selection.deleteFromDocument();
  selection.getRangeAt(0).insertNode(document.createTextNode(paste));
  selection.collapseToEnd();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/paste_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/paste_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/paste_event)

## See also

- [cut](Web-API-Element-cut_event--3d7cac706c.md) event
- [copy](Web-API-Element-copy_event--b579bdcbbe.md) event
