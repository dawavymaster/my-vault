---
title: 'MDN — Animation: playState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/playState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d257db00f7c769e5173be394da413eed9abb3dddbfd3e650ff5fa56d66c8d111
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — Animation: playState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: currentTime property](Web-API-Animation-currentTime--c3b2df2fa9.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/playState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/playstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/playstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Animation.playState`

## Reference text

The read-only **`Animation.playState`** property of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) returns an enumerated value describing the playback state of an animation.

## Value

- `idle`
  - : The current time of the animation is unresolved and there are no pending tasks.
- `running`
  - : The animation is running.
- `paused`
  - : The animation was suspended and the [Animation.currentTime](Web-API-Animation-currentTime--c3b2df2fa9.md) property is not updating.
- `finished`
  - : The animation has reached one of its boundaries and the [Animation.currentTime](Web-API-Animation-currentTime--c3b2df2fa9.md) property is not updating.

Previously, Web Animations defined a **`pending`** value to indicate that some asynchronous operation such as initiating playback was yet to complete. This is now indicated by the separate [Animation.pending](https://developer.mozilla.org/en-US/docs/Web/API/Animation/pending) property.

## Examples

In the [Growing/Shrinking Alice Game](https://codepen.io/rachelnabors/pen/PNYGZQ?editors=0010) example, players can get an ending with [Alice crying into a pool of tears](https://codepen.io/rachelnabors/pen/EPJdJx?editors=0010). In the game, for performance reasons, the tears should only be animating when they're visible. So they must be paused as soon as they are animated like so:

```js
// Setting up the tear animations

tears.forEach((el) => {
  el.animate(tearsFalling, {
    delay: getRandomMsRange(-1000, 1000), // randomized for each tear
    duration: getRandomMsRange(2000, 6000), // randomized for each tear
    iterations: Infinity,
    easing: "cubic-bezier(0.6, 0.04, 0.98, 0.335)",
  });
  el.pause();
});

// Play the tears falling when the ending needs to be shown.

tears.forEach((el) => {
  el.play();
});

// Reset the crying tears animations and pause them.

tears.forEach((el) => {
  el.pause();
  el.currentTime = 0;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/playState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/playState)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation](Web-API-Animation--17408d4e35.md) for other methods and properties you can use to control web page animation.
