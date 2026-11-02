---
title: 'MDN — Animation: playbackRate property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/playbackRate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d681baabf4ee72b80ad9e3437e564ed9c3e364dad70bec8ab96e4c089c9537d5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — Animation: playbackRate property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: playState property](Web-API-Animation-playState--00f789dade.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [Using the Web Animations API](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/playbackRate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/playbackrate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/playbackrate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Animation.playbackRate`

## Reference text

The **`Animation.playbackRate`** property of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) returns or sets the playback rate of the animation.

Animations have a **playback rate** that provides a scaling factor from the rate of change of the animation's [timeline](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline) time values to the animation's current time. The playback rate is initially `1`.

## Value

Takes a number that can be 0, negative, or positive. Negative values reverse the animation. The value is a scaling factor, so for example a value of 2 would double the playback rate.

> [!NOTE]
> Setting an animation's `playbackRate` to `0` effectively pauses the animation (however, its [playState](Web-API-Animation-playState--00f789dade.md) does not necessarily become `paused`).

## Examples

In the [Growing/Shrinking Alice Game](https://codepen.io/rachelnabors/pen/PNYGZQ?editors=0010) example, clicking or tapping the bottle causes Alice's growing animation (`aliceChange`) to reverse, causing her to shrink:

```js
const shrinkAlice = () => {
  aliceChange.playbackRate = -1;
  aliceChange.play();
};

// On tap or click, Alice will shrink.
bottle.addEventListener("mousedown", shrinkAlice);
bottle.addEventListener("touchstart", shrinkAlice);
```

Contrariwise, clicking on the cake causes her to "grow," playing `aliceChange` forwards again:

```js
const growAlice = () => {
  aliceChange.playbackRate = 1;
  aliceChange.play();
};

// On tap or click, Alice will grow.
cake.addEventListener("mousedown", growAlice);
cake.addEventListener("touchstart", growAlice);
```

In another example, the [Red Queen's Race Game](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md), Alice and the Red Queen are constantly slowing down:

```js
setInterval(() => {
  // Make sure the playback rate never falls below .4
  if (redQueenAlice.playbackRate > 0.4) {
    redQueenAlice.updatePlaybackRate(redQueenAlice.playbackRate * 0.9);
  }
}, 3000);
```

But clicking or tapping on them causes them to speed up by multiplying their `playbackRate`:

```js
const goFaster = () => {
  redQueenAlice.updatePlaybackRate(redQueenAlice.playbackRate * 1.1);
};

document.addEventListener("click", goFaster);
document.addEventListener("touchstart", goFaster);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/playbackRate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/playbackRate)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation](Web-API-Animation--17408d4e35.md)
