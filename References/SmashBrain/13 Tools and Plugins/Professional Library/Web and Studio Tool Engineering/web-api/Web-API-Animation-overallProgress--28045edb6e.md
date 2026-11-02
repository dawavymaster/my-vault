---
title: 'MDN — Animation: overallProgress property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/overallProgress
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b363e54a8ef357fd71b54f0e479493b7aad5303c6f75c9de20d517b937efa659
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 462
---

# MDN — Animation: overallProgress property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: currentTime property](Web-API-Animation-currentTime--c3b2df2fa9.md) · [Animation: playState property](Web-API-Animation-playState--00f789dade.md) · [Element: animate() method](Web-API-Element-animate--327b01fe89.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [KeyframeEffect: KeyframeEffect() constructor](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/overallProgress) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/overallprogress/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/overallprogress/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Animation.overallProgress`

## Reference text

The **`overallProgress`** read-only property of the [Animation](Web-API-Animation--17408d4e35.md) interface returns a number between `0` and `1` indicating the animation's overall progress towards its finished state. This is the overall progress across all of the animation's iterations, not each individual iteration.

`overallProgress` works consistently across all animations, regardless of the type of [timeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline).

## Value

A number between `0` and `1`, or `null` if the animation lacks a timeline, is inactive or hasn't been played yet, or if its [currentTime](Web-API-Animation-currentTime--c3b2df2fa9.md) is set to a non-time value.

If the animation's [`iterations`](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) property is set to `Infinity`, or if its [currentTime](Web-API-Animation-currentTime--c3b2df2fa9.md) is set to a negative value, `overallProgress` will return `0`.

If the animation's [`duration`](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) is set to `0`, `overallProgress` will return `1`.

## Examples

### Displaying a percentage progress

This demo uses `overallProgress` to create a "percentage progress" readout, which is displayed to the screen while an animation runs.

### HTML

The HTML contains a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to press to start the animation, a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element in which to display the percentage progress, and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) that will be animated.

```html
<button>Run animation</button>
<p class="progress">Progress: 0%</p>
<div class="box"></div>
```

The demo's CSS provides some rudimentary styling, which is not important for understanding how the JavaScript works, therefore we have hidden it for brevity.

```css hidden
* {
  box-sizing: border-box;
}

html {
  font-family: "Helvetica", "Arial", sans-serif;
}

body {
  width: 500px;
  margin: 0 auto;
  padding: 20px;
}

.progress {
  font-weight: bold;
}

.box {
  width: 100px;
  height: 100px;
  border-radius: 40px 20px;
  border: 10px solid black;
  background: lightseagreen;
  margin: 0 auto;
}
```

### JavaScript

In the JavaScript, we start off by grabbing references to the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), and [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements.

We then create:

- an `animation` variable which will reference the animation, once we've created it
- a [keyframes](Web-API-Web_Animations_API-Keyframe_Formats--67a851192b.md) array
- an options object containing timing properties.

```js
const btn = document.querySelector("button");
const progress = document.querySelector(".progress");
const box = document.querySelector(".box");

let animation;

const keyframes = [{ rotate: "0deg" }, { rotate: "360deg" }];

const timingProps = {
  duration: 3000,
  iterations: 1,
};
```

Next we add a `"click"` event listener to the `<button>` via [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) so that, when pressed, it:

1. Starts the animation running using [Element.animate()](Web-API-Element-animate--327b01fe89.md), passing it the keyframes and options defined earlier and assigning the returned [Animation](Web-API-Animation--17408d4e35.md) instance to the `animation` variable.
2. Runs a function called `updateProgress()` via the [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) method, which handles updating the percentage process display.

```js
btn.addEventListener("click", () => {
  // Animate the box
  animation = box.animate(keyframes, timingProps);
  // Start updating the progress percentage via rAF()
  requestAnimationFrame(updateProgress);
});
```

Now let's define the `updateProgress()` function. This queries [Animation.playState](Web-API-Animation-playState--00f789dade.md) to see if the animation is not finished. If it isn't finished, we grab the current value of `overallProgress`, multiplying it by 100 and rounding the result down to convert it to a whole percentage number, then update the `<p>` element's [textContent](Web-API-Node-textContent--bc984df7ef.md) value with it. We then call `requestAnimationFrame(updateProgress)` again to re-run the progress percentage update.

If the animation is finished, we replace the percentage progress with a "Finished!" message, and don't call `requestAnimationFrame(updateProgress)`, so the progress percentage updates stop.

```js
function updateProgress() {
  // Check if the animation is finished
  if (animation.playState !== "finished") {
    // Convert overallProgress to a whole number percentage
    const progressPercentage = Math.floor(animation.overallProgress * 100);
    // Update the progress paragraph with the percentage
    progress.textContent = `Progress: ${progressPercentage}%`;
    // Only request the next frame if the animation is not finished
    requestAnimationFrame(updateProgress);
  } else {
    progress.textContent = "Finished!";
  }
}
```

### Result

The output looks like this. Try pressing the button to see the animation and associated progress indicator run.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/overallProgress)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/overallProgress)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/overallProgress)

## See also

- [Animation](Web-API-Animation--17408d4e35.md) for other methods and properties you can use to control web page animation.
- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
