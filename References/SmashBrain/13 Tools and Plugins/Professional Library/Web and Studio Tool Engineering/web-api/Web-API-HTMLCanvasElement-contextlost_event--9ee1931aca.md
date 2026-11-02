---
title: 'MDN — HTMLCanvasElement: contextlost event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextlost_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20b2bac33556c9d1aaa97e47c6cb58f196787b092144b77b9819e83560f83454
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — HTMLCanvasElement: contextlost event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: isContextLost() method](Web-API-CanvasRenderingContext2D-isContextLost--2ad0d7e195.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextlost_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/contextlost_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/contextlost_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLCanvasElement.contextlost_event`

## Reference text

The **`contextlost`** event of the [Canvas API](Web-API-Canvas_API--69725bfffc.md) is fired if the user agent detects that the backing storage associated with a [`CanvasRenderingContext2D`](Web-API-CanvasRenderingContext2D--5eedd329b2.md) context is lost.
Contexts can be lost for several reasons like driver crashes or the application runs out of memory, etc.

By default the user agent will attempt to restore the context and then fire the [`contextrestored` event](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextrestored_event).
User code can prevent the context from being restored by calling [`Event.preventDefault()`](Web-API-Event-preventDefault--09dc14c50e.md) during event handling.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("contextlost", (event) => { })

oncontextlost = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Example

The code fragment below detects the `contextlost` event.

```js
const canvas = document.getElementById("canvas");

canvas.addEventListener("contextlost", (event) => {
  console.log(event);
});
```

To prevent the context from being restored the code might instead look like this:

```js
const canvas = document.getElementById("canvas");

canvas.addEventListener("contextlost", (event) => {
  event.preventDefault();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextlost_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextlost_event)

## See also

- [`HTMLCanvasElement: contextrestored` event](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextrestored_event)
- [`CanvasRenderingContext2D.isContextLost()`](Web-API-CanvasRenderingContext2D-isContextLost--2ad0d7e195.md)
- [`OffscreenCanvas: contextlost` event](Web-API-OffscreenCanvas-contextlost_event--f748d7f92b.md)
