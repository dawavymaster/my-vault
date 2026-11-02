---
title: 'MDN — Window: pageshow event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/pageshow_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3dc2208eae57db82554fe34cc3cd91d66a65a10cb7de255addbe0ce2fc8d429
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — Window: pageshow event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prerender](../glossary/Glossary-Prerender--b20e851161.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [Document: prerenderingchange event](Web-API-Document-prerenderingchange_event--94010a1258.md) · [Document: visibilitychange event](Web-API-Document-visibilitychange_event--5146f1b75c.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageshow_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/pageshow_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/pageshow_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Window.pageshow_event`

## Reference text

The **`pageshow`** event is sent to a [Window](Web-API-Window--0813be973f.md) when the browser navigates to a new document.

This includes:

- Initially loading the page.
- Navigating to the page from another page in the same window or tab.
- Restoring a frozen page on mobile OSes.
- Returning to the page using the browser's forward or back buttons (including when restored from the [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)).
- Opening a page in a background tab.
- [Prerendering](../glossary/Glossary-Prerender--b20e851161.md) a page, even before it is activated.

> [!WARNING]
> Despite the name, the `pageshow` event does not fire when the page is actually _shown_ to the user. For example, it may be opened in a background tab or prerendered. If you are interested in responding to the page being shown to the user, use the following events:
>
> - [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/window/pagereveal_event): Sent when a page is first rendered.
> - [visibilitychange](Web-API-Document-visibilitychange_event--5146f1b75c.md): Sent each time a page's visibility changes.
> - [prerenderingchange](Web-API-Document-prerenderingchange_event--94010a1258.md): Sent when a prerendered page is activated.

> [!NOTE]
> During the initial page load, the `pageshow` event fires _after_ the [load](Web-API-Window-load_event--2e859ee927.md) event.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("pageshow", (event) => { })

onpageshow = (event) => { }
```

## Event type

A [PageTransitionEvent](https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageshow_event)

## Event handler aliases

In addition to the `Window` interface, the event handler property `onpageshow` is also available on the following targets:

- [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md)
- [HTMLFrameSetElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFrameSetElement)
- [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)

## Examples

This example sets up event handlers for events listed in the array `events`. The handler, `eventLogger()`, logs the type of event that occurred to the console, and includes the value of the [persisted](https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent/persisted) flag on `pageshow` and `pagehide` events.

### JavaScript

```js
const events = ["pagehide", "pageshow", "unload", "load"];

const eventLogger = (event) => {
  switch (event.type) {
    case "pagehide":
    case "pageshow": {
      let isPersisted = event.persisted ? "persisted" : "not persisted";
      console.log(`Event: ${event.type} - ${isPersisted}`);
      break;
    }
    default:
      console.log(`Event: ${event.type}`);
      break;
  }
};

events.forEach((eventName) => window.addEventListener(eventName, eventLogger));
```

### HTML

```html
<p>
  Open the console and watch the output as you navigate to and from this page.
  Try loading new pages into this tab, then navigating forward and backward
  through history, noting the events' output to the log.
</p>
```

### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageshow_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageshow_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageshow_event)

## See also

- [pagehide](Web-API-Window-pagehide_event--1f4c21f66a.md)
