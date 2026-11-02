---
title: 'MDN — Element: transitionrun event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionrun_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e59efefc7747e63d36cd10d5c26684cb86dda33be0073a9fe13f125fb34ab8f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — Element: transitionrun event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: transitioncancel event](Web-API-Element-transitioncancel_event--34eb82872c.md) · [Element: transitionend event](Web-API-Element-transitionend_event--0c6ee4534b.md) · [Element: transitionstart event](Web-API-Element-transitionstart_event--f1940a427d.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionrun_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/transitionrun_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/transitionrun_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.transitionrun_event`

## Reference text

The **`transitionrun`** event is fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md) is first created, i.e., before any [transition-delay](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md) has begun.

This event is not cancelable.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("transitionrun", (event) => { })

ontransitionrun = (event) => { }
```

## Event type

A [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionrun_event)

## Examples

This code adds a listener to the `transitionrun` event:

```js
el.addEventListener("transitionrun", () => {
  console.log(
    "Transition is running but hasn't necessarily started transitioning yet",
  );
});
```

The same, but using the `ontransitionrun` property instead of `addEventListener()`:

```js
el.ontransitionrun = () => {
  console.log(
    "Transition started running, and will start transitioning when the transition delay has expired",
  );
};
```

### Live example

In the following example, we have a simple [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element, styled with a transition that includes a delay:

```html
<div class="transition">Hover over me</div>
<div class="message"></div>
```

```css
.transition {
  width: 100px;
  height: 100px;
  background: red;
  transition-property: transform, background;
  transition-duration: 2s;
  transition-delay: 1s;
}

.transition:hover {
  transform: rotate(90deg);
  background: transparent;
}
```

To this, we'll add some JavaScript to indicate where the [transitionstart](Web-API-Element-transitionstart_event--f1940a427d.md) and `transitionrun` events fire.

```js
const el = document.querySelector(".transition");
const message = document.querySelector(".message");

el.addEventListener("transitionrun", () => {
  message.textContent = "transitionrun fired";
});

el.addEventListener("transitionstart", () => {
  message.textContent = "transitionstart fired";
});

el.addEventListener("transitionend", () => {
  message.textContent = "transitionend fired";
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionrun_event)

The difference is that:

- `transitionrun` fires when the transition is created (i.e., at the start of any delay).
- `transitionstart` fires when the actual animation has begun (i.e., at the end of any delay).

The `transitionrun` will occur even if the transition is canceled before the delay expires. If there is no transition delay or if transition-delay is negative, both `transitionrun` and `transitionstart` are fired.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionrun_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionrun_event)

## See also

- The [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md) interface
- CSS properties: [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md), [transition-delay](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md), [transition-duration](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property), [transition-timing-function](../web-css/Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)
- Related events: [transitionend](Web-API-Element-transitionend_event--0c6ee4534b.md), [transitionstart](Web-API-Element-transitionstart_event--f1940a427d.md), [transitioncancel](Web-API-Element-transitioncancel_event--34eb82872c.md)
