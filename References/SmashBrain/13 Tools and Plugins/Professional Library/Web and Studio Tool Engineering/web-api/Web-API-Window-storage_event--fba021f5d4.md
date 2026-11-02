---
title: 'MDN — Window: storage event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6e3289bd079b6bf4fbcc7a04b52215b2ba9d920a8d8674d67e7544a90a1b709f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — Window: storage event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md) · [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md) · [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md) · [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/storage_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/storage_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Window.storage_event`

## Reference text

The **`storage`** event of the [Window](Web-API-Window--0813be973f.md) interface fires when another document that shares the same storage area (either [localStorage](Web-API-Window-localStorage--1597ace4bb.md) or [sessionStorage](Web-API-Window-sessionStorage--2a5de93eb9.md)) as the current window updates that storage area. The event is _not_ fired on the window that made the change.

- For `localStorage`, the event is fired in all other [browsing contexts](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) that are in the same origin as the initiating document. This includes other tabs with the same origin.
- For `sessionStorage`, the event is fired in all other [browsing contexts](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) that are in the same origin and the same top-level browsing context as the initiating document. This only includes embedded iframes, if any, in the same tab, and not other tabs.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("storage", (event) => { })

onstorage = (event) => { }
```

## Event type

A [StorageEvent](Web-API-StorageEvent--9d700c5fe5.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event)

## Event handler aliases

In addition to the `Window` interface, the event handler property `onstorage` is also available on the following targets:

- [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md)
- [HTMLFrameSetElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFrameSetElement)
- [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)

## Examples

Log the `sampleList` item to the console when the `storage` event fires:

```js
window.addEventListener("storage", () => {
  // When local storage changes, dump the list to
  // the console.
  console.log(JSON.parse(window.localStorage.getItem("sampleList")));
});
```

The same action can be achieved using the `onstorage` event handler property:

```js
window.onstorage = () => {
  // When local storage changes, dump the list to
  // the console.
  console.log(JSON.parse(window.localStorage.getItem("sampleList")));
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event)

## See also

- [Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Storage%20API)
- [Using the Web Storage API](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md)
- [Responding to storage changes with the StorageEvent](Web-API-Web_Storage_API-Using_the_Web_Storage_API--004f17f5d3.md)
