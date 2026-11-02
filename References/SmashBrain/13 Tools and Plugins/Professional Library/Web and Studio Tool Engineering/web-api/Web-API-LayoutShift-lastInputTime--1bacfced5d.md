---
title: 'MDN — LayoutShift: lastInputTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/lastInputTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8dfb489050ff9c6e63c29d98c30869a46bd06c68f9d5d9eba64fde8b174b1714
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
upstream_status:
- experimental
---

# MDN — LayoutShift: lastInputTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Element: keydown event](Web-API-Element-keydown_event--7523c4fd47.md) · [Element: mousedown event](Web-API-Element-mousedown_event--83f9e3e2e2.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Element: pointerdown event](Web-API-Element-pointerdown_event--c56a6068bc.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/lastInputTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/layoutshift/lastinputtime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/layoutshift/lastinputtime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.LayoutShift.lastInputTime`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/lastInputTime)

The **`lastInputTime`** read-only property of the [LayoutShift](Web-API-LayoutShift--923ea952f1.md) interface returns the time of the most recent excluding input or `0` if no excluding input has occurred.

Layout shifts are only bad if the user wasn't expecting them. Layout shift metrics like [CLS](https://developer.mozilla.org/en-US/docs/Glossary/CLS) exclude shifts that occurred soon after certain user interactions. These interactions are called _excluding inputs_. Excluding inputs are:

- Any events which signal a user's active interaction with the document: ([`mousedown`](Web-API-Element-mousedown_event--83f9e3e2e2.md), [`keydown`](Web-API-Element-keydown_event--7523c4fd47.md), and [`pointerdown`](Web-API-Element-pointerdown_event--c56a6068bc.md))
- Any events which directly changes the size of the viewport.
- [`change`](Web-API-HTMLElement-change_event--3e16bb6ca6.md) events.

The [`mousemove`](Web-API-Element-mousemove_event--91b7a9afc4.md) and [`pointermove`](Web-API-Element-pointermove_event--ffd02d57ee.md) events are **not** excluding inputs.

## Value

A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the most recent excluding input time or `0` if no excluding input has occurred.

## Examples

### Logging last input times

Log excluding input times if excluding input has occurred.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    if (entry.lastInputTime) {
      console.log(entry.lastInputTime);
    }
  });
});

observer.observe({ type: "layout-shift", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/lastInputTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/lastInputTime)

## See also

- [LayoutShift.hadRecentInput](https://developer.mozilla.org/en-US/docs/Web/API/LayoutShift/hadRecentInput)
