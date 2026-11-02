---
title: 'MDN — OffscreenCanvas: contextlost event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/contextlost_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 22575d16ed69e35dab9d2e7e7183b2d2e9d7f6452d89e39d471d33e04a771d5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — OffscreenCanvas: contextlost event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLCanvasElement: contextlost event](Web-API-HTMLCanvasElement-contextlost_event--9ee1931aca.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [OffscreenCanvasRenderingContext2D](Web-API-OffscreenCanvasRenderingContext2D--649d555c1f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/contextlost_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/contextlost_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/contextlost_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.OffscreenCanvas.contextlost_event`

## Reference text

The **`contextlost`** event of the [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) interface is fired if the browser detects that the [`OffscreenCanvasRenderingContext2D`](Web-API-OffscreenCanvasRenderingContext2D--649d555c1f.md) context is lost.
Contexts can be lost for several reasons, such as an associated GPU driver crashes, or the application runs out of memory, and so on.

By default the user agent will attempt to restore the context and then fire the [`contextrestored` event](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/contextrestored_event).
User code can prevent the context from being restored by calling [`Event.preventDefault()`](Web-API-Event-preventDefault--09dc14c50e.md) during event handling.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("contextlost", (event) => { })

oncontextlost = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

The code fragment below detects the `contextlost` event.

```js
const canvas = new OffscreenCanvas(256, 256);
const gl = offscreen.getContext("2d");

// Do drawing etc

canvas.addEventListener("contextlost", (event) => {
  console.log(event);
});
```

To prevent the context from being restored the event handler code might instead look like this:

```js
canvas.addEventListener("contextlost", (event) => {
  event.preventDefault();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/contextlost_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/contextlost_event)

## See also

- [`OffScreenCanvas: contextrestored` event](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/contextrestored_event)
- [`OffscreenCanvasRenderingContext2D.isContextLost()`](Web-API-OffscreenCanvasRenderingContext2D--649d555c1f.md)
- [`HTMLCanvasElement: contextlost` event](Web-API-HTMLCanvasElement-contextlost_event--9ee1931aca.md)
