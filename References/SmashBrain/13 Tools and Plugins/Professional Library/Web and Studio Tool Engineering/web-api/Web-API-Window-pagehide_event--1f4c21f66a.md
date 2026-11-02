---
title: 'MDN — Window: pagehide event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/pagehide_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ca6ec1f1fb8c7dba9bcb0108f093feb663ea8b8ccb1fde3e6e2b128981261b9b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 375
---

# MDN — Window: pagehide event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: visibilitychange event](Web-API-Document-visibilitychange_event--5146f1b75c.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md) · [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md) · [Window](Web-API-Window--0813be973f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagehide_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/pagehide_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/pagehide_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Window.pagehide_event`

## Reference text

The **`pagehide`** event is sent to a [Window](Web-API-Window--0813be973f.md) when the browser hides the current page in the process of presenting a different page from the session's history.

For example, when the user clicks the browser's Back button, the current page receives a `pagehide` event before the previous page is shown.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("pagehide", (event) => { })

onpagehide = (event) => { }
```

## Event type

A [PageTransitionEvent](https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagehide_event)

## Event handler aliases

In addition to the `Window` interface, the event handler property `onpagehide` is also available on the following targets:

- [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md)
- [HTMLFrameSetElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFrameSetElement)
- [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)

## Usage notes

Like the [`unload`](Web-API-Window-unload_event--c3a1465529.md)
and [`beforeunload`](Web-API-Window-beforeunload_event--10b47428bf.md) events, this event is not reliably fired by browsers, especially on mobile. For example, the `pagehide` event is not fired at all in the following scenario:

1. A mobile user visits your page.
2. The user then switches to a different app.
3. Later, the user closes the browser from the app manager.

However, unlike the `unload` and `beforeunload` events, this event is compatible with the [back/forward cache](https://web.dev/articles/bfcache) (bfcache), so adding a listener to this event will not prevent the page
from being included in the bfcache.

The best event to use to signal the end of a user's session is the [`visibilitychange`](Web-API-Document-visibilitychange_event--5146f1b75c.md) event. In browsers that don't support `visibilitychange` the `pagehide` event is the next-best alternative.

If you're specifically trying to detect page unload events, the `pagehide` event is the best option.

See the [Page Lifecycle API](https://developer.chrome.com/docs/web-platform/page-lifecycle-api) guide for more information about how this event relates to other events in the page lifecycle.

## Examples

In this example, an event handler is established to watch for `pagehide` events and to perform special handling if the page is being persisted for possible reuse.

```js
window.addEventListener("pagehide", (event) => {
  if (event.persisted) {
    /* the page isn't being discarded, so it can be reused later */
  }
});
```

This can also be written using the `onpagehide` event handler property on the [Window](Web-API-Window--0813be973f.md):

```js
window.onpagehide = (event) => {
  if (event.persisted) {
    /* the page isn't being discarded, so it can be reused later */
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagehide_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagehide_event)

## See also

- The [pageshow](Web-API-Window-pageshow_event--99eb0c8d97.md) event.
- [Page Lifecycle API](https://developer.chrome.com/docs/web-platform/page-lifecycle-api#developer-recommendations-for-each-state) gives best-practices guidance on handling page lifecycle behavior in your web applications.
- [PageLifecycle.js](https://github.com/GoogleChromeLabs/page-lifecycle): a JavaScript library that deals with cross-browser inconsistencies in page lifecycle behavior.
- [Back/forward cache](https://web.dev/articles/bfcache) explains what the back/forward cache is, and its implications for various page lifecycle events.
