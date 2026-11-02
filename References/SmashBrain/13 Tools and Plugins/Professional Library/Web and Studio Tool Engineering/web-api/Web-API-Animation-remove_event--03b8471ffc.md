---
title: 'MDN — Animation: remove event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/remove_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4fff13d036f8d39687e8482266ec8393314fdb664f1308f0fab0699038d22940
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — Animation: remove event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: persist() method](Web-API-Animation-persist--b1386c6471.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/remove_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/remove_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/remove_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Animation.remove_event`

## Reference text

The **`remove`** event of the [Animation](Web-API-Animation--17408d4e35.md) interface fires when the animation is [automatically removed](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md) by the browser.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("remove", (event) => { })

onremove = (event) => { }
```

## Event type

An [AnimationPlaybackEvent](https://developer.mozilla.org/en-US/docs/Web/API/AnimationPlaybackEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/remove_event)

## Examples

### Removing replaced animations

In this example we have a `<button id="start">` element, and an event listener that runs whenever the mouse moves. The [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md) event handler sets up an animation that animates the `<button>` to the position of the mouse pointer. This could result in a huge animations list, which could create a memory leak. For this reason, modern browsers automatically remove forwards-filling animations that are overridden by other animations.

The number of animations created is displayed. A `remove` event listener is used to count and display the number of animations removed as well.

All but one of the animations should eventually be removed.

#### HTML

```html
<button id="start">Click to drag</button>
<br />
<button id="reset">Reset example</button>
<p>
  Click the button to start the animation (disabled by default to protect those
  who suffer migraines when experiencing such animations).
</p>
<p>Animations created: <span id="count-created">0</span></p>
<p>Animations removed: <span id="count-removed">0</span></p>
```

#### CSS

```css
:root,
body {
  margin: 0;
  padding: 0;
  height: 100%;
}

button {
  margin: 0.5rem 0;
}
```

#### JavaScript

```js
const button = document.querySelector("#start");
let created = 0;
let removed = 0;

button.addEventListener(
  "click",
  () => {
    document.body.addEventListener("mousemove", (event) => {
      const animation = button.animate(
        { transform: `translate(${event.clientX}px, ${event.clientY}px)` },
        { duration: 500, fill: "forwards" },
      );
      created++;
      showCounts();

      // the remove event fires after the animation is removed
      animation.addEventListener("remove", () => {
        removed++;
        showCounts();
      });
    });
  },
  { once: true },
);

function showCounts() {
  document.getElementById("count-created").textContent = created;
  document.getElementById("count-removed").textContent = removed;
}

const reset = document.querySelector("#reset");
reset.addEventListener("click", () => {
  document.location.reload();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/remove_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/remove_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/remove_event)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation](Web-API-Animation--17408d4e35.md), [AnimationPlaybackEvent](https://developer.mozilla.org/en-US/docs/Web/API/AnimationPlaybackEvent)
- [Animation.replaceState](https://developer.mozilla.org/en-US/docs/Web/API/Animation/replaceState), to check whether an animation has been removed
- [Animation.persist()](Web-API-Animation-persist--b1386c6471.md), to prevent removal of an animation
