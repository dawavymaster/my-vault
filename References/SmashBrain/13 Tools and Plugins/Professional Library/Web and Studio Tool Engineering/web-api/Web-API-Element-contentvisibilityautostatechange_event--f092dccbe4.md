---
title: 'MDN — Element: contentvisibilityautostatechange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/contentvisibilityautostatechange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 74bb2f7e270f11c492467f47daa008924b6c25ae0f79cf5417cc86859218896d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — Element: contentvisibilityautostatechange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContentVisibilityAutoStateChangeEvent](Web-API-ContentVisibilityAutoStateChangeEvent--cc344dcdd9.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [CSS containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md) · [Using CSS containment](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) · [`contain` CSS property](../web-css/Web-CSS-Reference-Properties-contain--d523e131ee.md) · [`content-visibility` CSS property](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/contentvisibilityautostatechange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/contentvisibilityautostatechange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/contentvisibilityautostatechange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.contentvisibilityautostatechange_event`

## Reference text

The **`contentvisibilityautostatechange`** event fires on any element with [content-visibility: auto](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) set on it when it starts or stops being [relevant to the user](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) and [skipping its contents](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md).

While the element is not relevant (between the start and end events), the user agent skips an element's rendering, including layout and painting, which can significantly improve page rendering speed.
The `contentvisibilityautostatechange` event provides a way for an app's code to also start or stop rendering processes (e.g., drawing on a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)) when they are not needed, thereby conserving processing power.

Note that even when hidden from view, element contents will remain semantically relevant (e.g., to assistive technology users), so this signal should not be used to skip significant semantic DOM updates.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("contentvisibilityautostatechange", (event) => { })

oncontentvisibilityautostatechange = (event) => { }
```

## Event type

A [ContentVisibilityAutoStateChangeEvent](Web-API-ContentVisibilityAutoStateChangeEvent--cc344dcdd9.md).

## Examples

```js
const canvasElem = document.querySelector("canvas");

canvasElem.addEventListener("contentvisibilityautostatechange", stateChanged);
canvasElem.style.contentVisibility = "auto";

function stateChanged(event) {
  if (event.skipped) {
    stopCanvasUpdates(canvasElem);
  } else {
    startCanvasUpdates(canvasElem);
  }
}

// Call this when the canvas updates need to start.
function startCanvasUpdates(canvas) {
  // …
}

// Call this when the canvas updates need to stop.
function stopCanvasUpdates(canvas) {
  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/contentvisibilityautostatechange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/contentvisibilityautostatechange_event)

## See also

- [ContentVisibilityAutoStateChangeEvent](Web-API-ContentVisibilityAutoStateChangeEvent--cc344dcdd9.md)
- [CSS Containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md)
- The [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property
- The [contain](../web-css/Web-CSS-Reference-Properties-contain--d523e131ee.md) property
