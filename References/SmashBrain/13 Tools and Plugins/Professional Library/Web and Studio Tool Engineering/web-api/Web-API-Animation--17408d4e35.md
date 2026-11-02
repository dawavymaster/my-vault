---
title: MDN — Animation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 23ecac3501cff478b2d9f024d3d3d4244bbacf43dd5ab8393da2f25bd004ae50
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 422
---

# MDN — Animation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation: Animation() constructor](Web-API-Animation-Animation--caf82dd4a7.md) · [Animation: commitStyles() method](Web-API-Animation-commitStyles--16e41e2953.md) · [Animation: currentTime property](Web-API-Animation-currentTime--c3b2df2fa9.md) · [Animation: finish() method](Web-API-Animation-finish--11e8176ce6.md) · [Animation: finish event](Web-API-Animation-finish_event--126d08f64c.md) · [Animation: overallProgress property](Web-API-Animation-overallProgress--28045edb6e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Animation`

## Reference text

The **`Animation`** interface of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) represents a single animation player and provides playback controls and a timeline for an animation node or source.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation)

## Constructor

- [Animation()](Web-API-Animation-Animation--caf82dd4a7.md)
  - : Creates a new `Animation` object instance.

## Instance properties

- [Animation.currentTime](Web-API-Animation-currentTime--c3b2df2fa9.md)
  - : The current time value of the animation in milliseconds, whether running or paused. If the animation lacks a [timeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline), is inactive or hasn't been played yet, its value is `null`.
- [Animation.effect](https://developer.mozilla.org/en-US/docs/Web/API/Animation/effect)
  - : Gets and sets the [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect) associated with this animation. This will usually be a [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) object.
- [Animation.finished](https://developer.mozilla.org/en-US/docs/Web/API/Animation/finished) *[read-only]*
  - : Returns the current finished Promise for this animation.
- [Animation.id](https://developer.mozilla.org/en-US/docs/Web/API/Animation/id)
  - : Gets and sets the `String` used to identify the animation.
- [Animation.overallProgress](Web-API-Animation-overallProgress--28045edb6e.md) *[read-only]*
  - : Returns a number between `0` and `1` indicating the animation's overall progress towards its finished state.
- [Animation.pending](https://developer.mozilla.org/en-US/docs/Web/API/Animation/pending) *[read-only]*
  - : Indicates whether the animation is currently waiting for an asynchronous operation such as initiating playback or pausing a running animation.
- [Animation.playState](Web-API-Animation-playState--00f789dade.md) *[read-only]*
  - : Returns an enumerated value describing the playback state of an animation.
- [Animation.playbackRate](Web-API-Animation-playbackRate--df62ce22f8.md)
  - : Gets or sets the playback rate of the animation.
- [Animation.ready](Web-API-Animation-ready--809700aa38.md) *[read-only]*
  - : Returns the current ready Promise for this animation.
- [Animation.replaceState](https://developer.mozilla.org/en-US/docs/Web/API/Animation/replaceState) *[read-only]*
  - : Indicates whether the animation is active, has been automatically removed after being replaced by another animation, or has been explicitly persisted by a call to [Animation.persist()](Web-API-Animation-persist--b1386c6471.md).
- [Animation.startTime](Web-API-Animation-startTime--eeb7b5bf19.md)
  - : Gets or sets the scheduled time when an animation's playback should begin.
- [Animation.timeline](https://developer.mozilla.org/en-US/docs/Web/API/Animation/timeline)
  - : Gets or sets the [timeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline) associated with this animation.

## Instance methods

- [Animation.cancel()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel)
  - : Clears all [keyframeEffects](Web-API-KeyframeEffect--7b819aad49.md) caused by this animation and aborts its playback.
- [Animation.commitStyles()](Web-API-Animation-commitStyles--16e41e2953.md)
  - : Commits the current styling state of an animation to the element being animated, even after that animation has been removed. It will cause the current styling state to be written to the element being animated, in the form of properties inside a `style` attribute.
- [Animation.finish()](Web-API-Animation-finish--11e8176ce6.md)
  - : Seeks either end of an animation, depending on whether the animation is playing or reversing.
- [Animation.pause()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/pause)
  - : Suspends playing of an animation.
- [Animation.persist()](Web-API-Animation-persist--b1386c6471.md)
  - : Explicitly persists an animation, preventing it from being [automatically removed](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md) when another animation replaces it.
- [Animation.play()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/play)
  - : Starts or resumes playing of an animation, or begins the animation again if it previously finished.
- [Animation.reverse()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/reverse)
  - : Reverses playback direction, stopping at the start of the animation. If the animation is finished or unplayed, it will play from end to beginning.
- [Animation.updatePlaybackRate()](Web-API-Animation-updatePlaybackRate--2c18d63386.md)
  - : Sets the speed of an animation after first synchronizing its playback position.

## Events

- [cancel](https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel_event)
  - : Fires when the [Animation.cancel()](https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel) method is called or when the animation enters the `"idle"` play state from another state.
- [finish](Web-API-Animation-finish_event--126d08f64c.md)
  - : Fires when the animation finishes playing.
- [remove](Web-API-Animation-remove_event--03b8471ffc.md)
  - : Fires when the animation is [automatically removed](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md) by the browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
