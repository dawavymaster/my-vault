---
title: MDN — Web animation API tips and tricks
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Tips
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49c07400f4a1fdaa9eb44616a451e409bffdd098392b84e7e370e7f4a7d17499
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 594
---

# MDN — Web animation API tips and tricks

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation: Animation() constructor](Web-API-Animation-Animation--caf82dd4a7.md) · [Animation: finish() method](Web-API-Animation-finish--11e8176ce6.md) · [Element: animate() method](Web-API-Element-animate--327b01fe89.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [Keyframe Formats](Web-API-Web_Animations_API-Keyframe_Formats--67a851192b.md) · [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Tips) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_animations_api/tips/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_animations_api/tips/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Animations](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Tips)

CSS animations make it possible to do incredible things with the elements that make up your documents and apps. There are things you might want to do that aren't obvious and many clever ways to do things that may not be immediately apparent. This article is a collection of tips and tricks we've found that will hopefully make your work easier, including how to re-run a completed animation.

## Run an animation again

The [CSS Animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) specification doesn't offer a way to run an animation again. You can't just set the element's [animation-play-state](../web-css/Web-CSS-Reference-Properties-animation-play-state--632355d19f.md) to `"running"` again once the animation ends. Instead, you have to use JavaScript to get a completed animation to replay.

This is one way to do it that is a stable and reliable method.

### HTML

First, let's define the HTML for a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) we wish to animate and a button that will play (or replay) the animation.

```html
<div class="box"></div>
<button class="runButton">Run the animation</button>
```

### CSS

Let's style the box using CSS.

```css
.box {
  width: 100px;
  height: 100px;
  border: 1px solid black;
  margin-bottom: 1rem;
}
```

### JavaScript

Next, we'll look at the JavaScript that does the work. The `playAnimation()` function is to be called when the user clicks on the run button. Instead of using the [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule, we [define the keyframes in JavaScript](Web-API-Web_Animations_API-Keyframe_Formats--67a851192b.md).

```js
const box = document.querySelector(".box");
const button = document.querySelector(".runButton");

/*
  equivalent to the following CSS @keyframes

  @keyframes color-change {
    0% {
      background-color: grey;
    }
    100% {
      background-color: lime;
    }
  }
*/
const colorChangeFrames = { backgroundColor: ["grey", "lime"] };

function playAnimation() {
  box.animate(colorChangeFrames, 4000);
}
```

The `playAnimation` method calls the [Element.animate()](Web-API-Element-animate--327b01fe89.md) method on the box to play the animation. The `animate()` method takes a keyframe object or array of keyframe objects and animation and animation options as arguments. In this case, we pass the method the `colorChangeFrames` keyframe object and an animation duration.

We also need to add an event handler to our run button so it will actually do something:

```js
button.addEventListener("click", playAnimation);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Tips)

## Waiting for an animation to complete before stopping

In the previous example, if the run button is clicked before the animation is completed, the current animation will abruptly stop and the animation will restart from the `0%` or `from` starting keyframe. If you would like the current animation iteration to be complete before starting a new one, we can disable the `run` button while the animation is running, reenabling it based on the [`finish`](Web-API-Animation-finish--11e8176ce6.md) event. Alternatively, if we want to enable multiple iterations of the animation, we can check to see if an animation is running on the element and increment the `animation-iteration` count for each button click while the animation is running.

In this example, we update our `playAnimation()` function to disable the button when clicked, and listen for the `finish` event to re-enable the button.

```html hidden
<div class="box"></div>
<button class="runButton">Run the animation</button>
```

```css hidden
.box {
  width: 100px;
  height: 100px;
  border: 1px solid black;
  margin-bottom: 1rem;
}
```

```js hidden
const box = document.querySelector(".box");
const button = document.querySelector(".runButton");
const colorChangeFrames = { backgroundColor: ["grey", "lime"] };

button.addEventListener("click", playAnimation);
```

```js
function playAnimation() {
  button.setAttribute("disabled", true);
  const anim = box.animate(colorChangeFrames, 4000);

  anim.addEventListener("finish", (event) => {
    button.removeAttribute("disabled");
  });
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Tips)

The code disables the button and starts the animation. The button is re-enabled when the animation completes.

## Stacking context in animations

The properties that are animated during a CSS animation behave as if they were included in the [will-change](../web-css/Web-CSS-Reference-Properties-will-change--12f5db4229.md) property declaration. Any property that would create a stacking context, if marked as `will-change`, makes the element receive a new stacking context.

In the case of [`animation-fill-mode: forwards`](../web-css/Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) (and `both`), the animated properties remain at their final keyframe state after the animation is finished. The properties keep the `will-change` status, so if a new stacking context is created during the animation and is still present at the end of the animation, the target element retains the stacking context after the animation has finished.

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation Interface](Web-API-Animation-Animation--caf82dd4a7.md)
- [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) module
