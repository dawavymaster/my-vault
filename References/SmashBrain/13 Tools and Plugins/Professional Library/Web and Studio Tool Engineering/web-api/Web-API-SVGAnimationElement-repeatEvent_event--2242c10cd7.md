---
title: 'MDN — SVGAnimationElement: repeatEvent event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/repeatEvent_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6fa1cd19b6c1d9909b92eca71d842496cbdc36ae9f1991b10bae20527933357f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — SVGAnimationElement: repeatEvent event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [SVGAnimationElement](Web-API-SVGAnimationElement--167c4c221b.md) · [SVG animation with SMIL](../web-svg/Web-SVG-Guides-SVG_animation_with_SMIL--5d93b3b8ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/repeatEvent_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimationelement/repeatevent_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimationelement/repeatevent_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.SVGAnimationElement.repeatEvent_event`

## Reference text

The **`repeatEvent`** event of the [SVGAnimationElement](Web-API-SVGAnimationElement--167c4c221b.md) interface is fired when the element's local timeline repeats. It will be fired each time the element repeats, after the first iteration.

> [!NOTE]
> Associated with the `repeatEvent` event is an integer that indicates which repeat iteration is beginning; this can be found in the `detail` property of the event object. The value is a 0-based integer, but the repeat event is not raised for the first iteration and so the observed values will be >= 1. This is supported in Firefox, but not in Chrome.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("repeatEvent", (event) => { })

onrepeat = (event) => { }
```

## Event type

A [TimeEvent](https://developer.mozilla.org/en-US/docs/Web/API/TimeEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/repeatEvent_event)

## Examples

### Animated circle

```html
<svg xmlns="http://www.w3.org/2000/svg" width="300px" height="100px">
  <title>SVG SMIL Animate with Path</title>
  <circle cx="0" cy="50" r="50" fill="blue" stroke="black" stroke-width="1">
    <animateMotion path="M 0 0 H 300 Z" dur="5s" repeatCount="indefinite" />
  </circle>
</svg>

<hr />

<ul></ul>
```

```css
ul {
  height: 100px;
  border: 1px solid #dddddd;
  overflow-y: scroll;
  padding: 10px 30px;
}
```

```js
let svgElem = document.querySelector("svg");
let animateElem = document.querySelector("animateMotion");
let list = document.querySelector("ul");

animateElem.addEventListener("beginEvent", () => {
  let listItem = document.createElement("li");
  listItem.textContent = "beginEvent fired";
  list.appendChild(listItem);
});

animateElem.addEventListener("repeatEvent", (e) => {
  let listItem = document.createElement("li");
  let msg = "repeatEvent fired";
  if (e.detail) {
    msg += `; repeat number: ${e.detail}`;
  }
  listItem.textContent = msg;
  list.appendChild(listItem);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/repeatEvent_event)

### Event handler property equivalent

Note that you can also create an event listener for the `repeat` event using the `onrepeat` event handler property:

```js
animateElem.onrepeat = () => {
  console.log("repeatEvent fired");
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/repeatEvent_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/repeatEvent_event)

## See also

- [SVG animation with SMIL](../web-svg/Web-SVG-Guides-SVG_animation_with_SMIL--5d93b3b8ff.md)
- [beginEvent](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/beginEvent_event) event
- [endEvent](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/endEvent_event) event
