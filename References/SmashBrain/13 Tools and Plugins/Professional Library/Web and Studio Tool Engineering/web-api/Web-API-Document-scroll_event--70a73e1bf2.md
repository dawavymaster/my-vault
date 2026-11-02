---
title: 'MDN — Document: scroll event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/scroll_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c4f690115b36868dd5ea5c1adeb2851bf5d421b1730e525a895b63205e9377a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — Document: scroll event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Throttle](../glossary/Glossary-Throttle--11f4ec9068.md) · [Document: scrollend event](Web-API-Document-scrollend_event--95695a78cc.md) · [Element: scroll event](Web-API-Element-scroll_event--e0fdf572f6.md) · [Element: scrollend event](Web-API-Element-scrollend_event--69da7c7414.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/scroll_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/scroll_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/scroll_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Document.scroll_event`

## Reference text

The **`scroll`** event fires when the document view has been scrolled.
To detect when scrolling has completed, see the [scrollend](Web-API-Document-scrollend_event--95695a78cc.md) event of `Document`.
For element scrolling, see [scroll](Web-API-Element-scroll_event--e0fdf572f6.md) event of `Element`.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("scroll", (event) => { })

onscroll = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

### Scroll event throttling

Since `scroll` events can fire at a high rate, the event handler shouldn't execute computationally expensive operations such as DOM modifications. If you notice a [jank](https://developer.mozilla.org/en-US/docs/Glossary/jank) while fast scrolling, you should consider [throttling](../glossary/Glossary-Throttle--11f4ec9068.md) the event.

Note that you may see code that throttles the `scroll` event handler using [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md). This is _useless_ because animation frame callbacks are fired at the same rate as `scroll` event handlers. Instead, you must measure the timeout yourself, such as by using [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md).

```js
let lastKnownScrollPosition = 0;
let ticking = false;

function doSomething(scrollPos) {
  // Do something with the scroll position
}

document.addEventListener("scroll", (event) => {
  lastKnownScrollPosition = window.scrollY;

  if (!ticking) {
    // Throttle the event to "do something" every 20ms
    setTimeout(() => {
      doSomething(lastKnownScrollPosition);
      ticking = false;
    }, 20);

    ticking = true;
  }
});
```

Alternatively, consider using [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) instead, which allows threshold-based listening.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/scroll_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/scroll_event)

## See also

- [Document: `scrollend` event](Web-API-Document-scrollend_event--95695a78cc.md)
- [Element: `scroll` event](Web-API-Element-scroll_event--e0fdf572f6.md)
- [Element: `scrollend` event](Web-API-Element-scrollend_event--69da7c7414.md)
