---
title: MDN — ContentVisibilityAutoStateChangeEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad89e98e882c459bd19b594b63824058ae00ac0cfc813eddefe1125ca11c2228
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — ContentVisibilityAutoStateChangeEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: contentvisibilityautostatechange event](Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md) · [Event](Web-API-Event--dafe6b375e.md) · [CSS containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md) · [Using CSS containment](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) · [`contain` CSS property](../web-css/Web-CSS-Reference-Properties-contain--d523e131ee.md) · [`content-visibility` CSS property](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentvisibilityautostatechangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentvisibilityautostatechangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ContentVisibilityAutoStateChangeEvent`

## Reference text

The **`ContentVisibilityAutoStateChangeEvent`** interface is the event object for the [contentvisibilityautostatechange](Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md) event, which fires on any element with [content-visibility: auto](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) set on it when it starts or stops being [relevant to the user](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) and [skipping its contents](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md).

While the element is not relevant (between the start and end events), the user agent skips an element's rendering, including layout and painting.
This can significantly improve page rendering speed.
The [contentvisibilityautostatechange](Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md) event provides a way for an app's code to also start or stop rendering processes (e.g., drawing on a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)) when they are not needed, thereby conserving processing power.

Note that even when hidden from view, element contents will remain semantically relevant (e.g., to assistive technology users), so this signal should not be used to skip significant semantic DOM updates.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent)

## Constructor

- [ContentVisibilityAutoStateChangeEvent()](https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent/ContentVisibilityAutoStateChangeEvent)
  - : Creates a new `ContentVisibilityAutoStateChangeEvent` object instance.

## Instance properties

_Inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [skipped](https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent/skipped) *[read-only]*
  - : Returns `true` if the user agent is skipping the element's rendering, or `false` otherwise.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentVisibilityAutoStateChangeEvent)

## See also

- The [contentvisibilityautostatechange](Web-API-Element-contentvisibilityautostatechange_event--f092dccbe4.md) event
- [CSS Containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md)
- The [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property
- The [contain](../web-css/Web-CSS-Reference-Properties-contain--d523e131ee.md) property
