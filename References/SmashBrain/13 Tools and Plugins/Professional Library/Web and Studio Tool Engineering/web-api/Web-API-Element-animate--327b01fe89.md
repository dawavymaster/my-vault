---
title: 'MDN — Element: animate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/animate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dfdd69c31ff10dc099e7ede3b97deb3f597845f59d316425d56aea290c8449e8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 574
---

# MDN — Element: animate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAnimations() method](Web-API-Element-getAnimations--d93d2be750.md) · [KeyframeEffect: KeyframeEffect() constructor](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/animate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/animate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.animate`

## Reference text

The [Element](Web-API-Element--269bf6482f.md) interface's **`animate()`** method
is a shortcut method which creates a new [Animation](Web-API-Animation--17408d4e35.md), applies it to the
element, then plays the animation. It returns the created [Animation](Web-API-Animation--17408d4e35.md)
object instance.

> [!NOTE]
> Elements can have multiple animations applied to them. You can get a list of the
> animations that affect an element by calling [Element.getAnimations()](Web-API-Element-getAnimations--d93d2be750.md).

## Syntax

```js-nolint
animate(keyframes, options)
```

### Parameters

- `keyframes`
  - : Either an array of keyframe objects, **or** a keyframe object whose
    properties are arrays of values to iterate over. See [Keyframe Formats](Web-API-Web_Animations_API-Keyframe_Formats--67a851192b.md) for more details.
- `options`
  - : Either an **integer representing the animation's duration** (in
    milliseconds), **or** an Object containing one or more timing properties described in the [`KeyframeEffect()` options parameter](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) and/or the following options:
    - `id` *[optional]*
      - : A property unique to `animate()`: A string with which to reference the animation.
    - `rangeEnd` *[optional]*
      - : Specifies the end of an animation's attachment range along its timeline, i.e., where along the timeline an animation will end. The JavaScript equivalent of the CSS [animation-range-end](../web-css/Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md) property. `rangeEnd` can take several different value types, as follows:
        - A string that can be `normal` (meaning no change to the animation's attachment range), a CSS [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) representing an offset, a `<timeline-range-name>`, or a `<timeline-range-name>` with a `<length-percentage>` following it. For example: `"normal"`, `"entry"`, or `"cover 100%"`.

          See [animation-range](../web-css/Web-CSS-Reference-Properties-animation-range--7fffec50d3.md) for a detailed description of the available values. Also check out the [View Timeline Ranges Visualizer](https://scroll-driven-animations.style/tools/view-timeline/ranges/), which shows exactly what the different values mean in an easy visual format.

        - An object containing `rangeName` (a string) and `offset` (a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)) properties representing a `<timeline-range-name>` and `<length-percentage>`, as described in the previous bullet. For example: `{ rangeName: "entry", offset: CSS.percent("100") }`.
        - A [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) representing an offset, for example: `CSS.percent("100")`.

    - `rangeStart` *[optional]*
      - : Specifies the start of an animation's attachment range along its timeline, i.e., where along the timeline an animation will start. The JavaScript equivalent of the CSS [animation-range-start](../web-css/Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md) property. `rangeStart` can take the same value types as `rangeEnd`.
    - `timeline` *[optional]*
      - : A property unique to `animate()`: The [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline) to associate with the animation. Defaults to [Document.timeline](https://developer.mozilla.org/en-US/docs/Web/API/Document/timeline). The JavaScript equivalent of the CSS [animation-timeline](../web-css/Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) property.

### Return value

Returns an [Animation](Web-API-Animation--17408d4e35.md).

## Examples

### Rotating and scaling

In this example we use the `animate()` method to rotate and scale an element.

#### HTML

```html
<div class="newspaper">Spinning newspaper<br />causes dizziness</div>
```

#### CSS

```css
html,
body {
  height: 100%;
}

body {
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: black;
}

.newspaper {
  padding: 0.5rem;
  text-transform: uppercase;
  text-align: center;
  background-color: white;
  cursor: pointer;
}
```

#### JavaScript

```js
const newspaperSpinning = [
  { transform: "rotate(0) scale(1)" },
  { transform: "rotate(360deg) scale(0)" },
];

const newspaperTiming = {
  duration: 2000,
  iterations: 1,
};

const newspaper = document.querySelector(".newspaper");

newspaper.addEventListener("click", () => {
  newspaper.animate(newspaperSpinning, newspaperTiming);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate)

### Down the Rabbit Hole demo

In the demo [Down the Rabbit Hole (with the Web Animation API)](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md), we use the convenient
`animate()` method to immediately create and play an animation on the
`#tunnel` element to make it flow upwards, infinitely. Notice the array of
objects passed as keyframes and also the timing options block.

```js
document.getElementById("tunnel").animate(
  [
    // keyframes
    { transform: "translateY(0px)" },
    { transform: "translateY(-300px)" },
  ],
  {
    // timing options
    duration: 1000,
    iterations: Infinity,
  },
);
```

### Implicit to/from keyframes

The browser can infer the start or end state of an animation by using the current state. By default, if a single keyframe is provided, it's treated as the end state, and the start state is inferred from the element's current computed style. However, you can specify the `offset` to indicate where the provided keyframe should be placed in the animation timeline.

```html hidden
<div>
  <img
    id="logo"
    src="/shared-assets/images/examples/firefox-logo.svg"
    alt="Firefox logo" />
</div>
<button id="run">Animate - use current as start</button>
<button id="run2">Animate - use current as end</button>
<button id="run3">Animate - use current as both ends</button>
```

```css hidden
div {
  width: 100%;
}

#logo {
  width: 200px;
  height: 200px;
}
```

```js
const logo = document.getElementById("logo");
document.getElementById("run").addEventListener("click", () => {
  logo.animate({ transform: "translateX(300px)" }, 1000);
});
document.getElementById("run2").addEventListener("click", () => {
  logo.animate({ transform: "translateX(300px)", offset: 0 }, 1000);
});
document.getElementById("run3").addEventListener("click", () => {
  logo.animate({ transform: "translateX(300px)", offset: 0.5 }, 1000);
});
```

We specified a single frame in the timeline, and the start and/or end states can be filled in to create a complete animation.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate)

### timeline, rangeStart, and rangeEnd

Typical usage of the `timeline`, `rangeStart`, and `rangeEnd` properties might look like this:

```js
const img = document.querySelector("img");

const timeline = new ViewTimeline({
  subject: img,
  axis: "block",
});

img.animate(
  {
    opacity: [0, 1],
    transform: ["scaleX(0)", "scaleX(1)"],
  },
  {
    fill: "both",
    duration: 1,
    timeline,
    rangeStart: "cover 0%",
    rangeEnd: "cover 100%",
  },
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate)

## See also

- [Animation](Web-API-Animation--17408d4e35.md)
- [Element.getAnimations()](Web-API-Element-getAnimations--d93d2be750.md)
- [animation-range-end](../web-css/Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md), [animation-range-start](../web-css/Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md), [animation-timeline](../web-css/Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
