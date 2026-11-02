---
title: 'MDN — Element: transitioncancel event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/transitioncancel_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5811ada86ced33b822814ee7c5dbc0ff246682658f553e9c6e471e43a23cc5cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — Element: transitioncancel event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: transitionend event](Web-API-Element-transitionend_event--0c6ee4534b.md) · [Element: transitionrun event](Web-API-Element-transitionrun_event--222124034d.md) · [Element: transitionstart event](Web-API-Element-transitionstart_event--f1940a427d.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitioncancel_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/transitioncancel_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/transitioncancel_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.transitioncancel_event`

## Reference text

The **`transitioncancel`** event is fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md) is canceled.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("transitioncancel", (event) => { })

ontransitioncancel = (event) => { }
```

## Event type

A [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitioncancel_event)

## Examples

This code gets an element that has a transition defined and adds a listener to the `transitioncancel` event:

```js
const transition = document.querySelector(".transition");

transition.addEventListener("transitioncancel", () => {
  console.log("Transition canceled");
});
```

The same, but using the `ontransitioncancel` property instead of `addEventListener()`:

```js
const transition = document.querySelector(".transition");

transition.ontransitioncancel = () => {
  console.log("Transition canceled");
};
```

### Live example

In the following example, we have a simple [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element, styled with a transition that includes a delay:

```html
<div class="transition"></div>
<div class="message"></div>
```

```css
.transition {
  width: 100px;
  height: 100px;
  background: red;
  transition-property: transform, background;
  transition-duration: 2s;
  transition-delay: 2s;
}

.transition:hover {
  transform: rotate(90deg);
  background: transparent;
}
```

To this, we'll add some JavaScript to indicate that the [`transitionstart`](Web-API-Element-transitionstart_event--f1940a427d.md), [`transitionrun`](Web-API-Element-transitionrun_event--222124034d.md), `transitioncancel`, and [`transitionend`](Web-API-Element-transitionend_event--0c6ee4534b.md) events fire. In this example, to cancel the transition, stop hovering over the transitioning box before the transition ends. For the transition end event to fire, stay hovered over the transition until the transition ends.

```js
const message = document.querySelector(".message");
const el = document.querySelector(".transition");

el.addEventListener("transitionrun", () => {
  message.textContent = "transitionrun fired";
});

el.addEventListener("transitionstart", () => {
  message.textContent = "transitionstart fired";
});

el.addEventListener("transitioncancel", () => {
  message.textContent = "transitioncancel fired";
});

el.addEventListener("transitionend", () => {
  message.textContent = "transitionend fired";
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitioncancel_event)

The `transitioncancel` event is fired if the transition is canceled in either direction after the `transitionrun` event occurs and before the `transitionend` is fired.

If there is no transition delay or duration, if both are 0s or neither is declared, there is no transition, and none of the transition events are fired.

If the `transitioncancel` event is fired, the `transitionend` event will not fire.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitioncancel_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitioncancel_event)

## See also

- The [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md) interface
- CSS properties: [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md), [transition-delay](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md), [transition-duration](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property), [transition-timing-function](../web-css/Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)
- Related events: [transitionrun](Web-API-Element-transitionrun_event--222124034d.md), [transitionstart](Web-API-Element-transitionstart_event--f1940a427d.md), [transitionend](Web-API-Element-transitionend_event--0c6ee4534b.md)
