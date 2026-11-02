---
title: MDN — `animation` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 063cbb1e566f6f1918ec39d9072503407c58c0454da173dcb86fc529d7c427a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1656
---

# MDN — `animation` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) · [Operable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.animation`

## Reference text

The **`animation`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property applies an animation between styles. It is a shorthand for [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md), [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md), [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md), [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md), [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md), [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md), and [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md).

[MDN InteractiveExample — CSS Demo: animation](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

```css interactive-example-choice
animation: 3s ease-in 1s infinite reverse both running slide-in;
```

```css interactive-example-choice
animation: 3s linear 1s infinite running slide-in;
```

```css interactive-example-choice
animation: 3s linear 1s infinite alternate slide-in;
```

```css interactive-example-choice
animation: 0.5s linear 1s infinite alternate slide-in;
```

```html interactive-example
<section class="flex-column" id="default-example">
  <div id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  background-color: #1766aa;
  margin: 20px;
  border: 5px solid #333333;
  width: 150px;
  height: 150px;
  border-radius: 50%;
}

@keyframes slide-in {
  from {
    margin-left: -20%;
  }
  to {
    margin-left: 100%;
  }
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)
- [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md)
- [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)
- [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md)
- [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md)
- [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md)
- [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md)
- [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md)
- [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)

### Reset-only sub-properties

This property resets the following CSS properties to their initial values:

- [animation-range-end](Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md)
- [animation-range-start](Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md)
- [animation-delay-end](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-delay-end)
- [animation-composition](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md)
- [animation-trigger](Web-CSS-Reference-Properties-animation-trigger--6d11e8831d.md)

## Syntax

```css
/* Duration | easing-function | delay |
iteration-count | direction | fill-mode | play-state | name */
animation: 3s ease-in 1s 2 reverse both paused slide-in;

/* Duration | easing-function | delay | name */
animation: 3s linear 1s slide-in;

/* Duration | name */
animation: 3s slide-in;

/* Multiple animations */
animation:
  3s linear slide-in,
  3s ease-out 5s slide-out;
```

### Values

This property is specified as a comma-separated list of `<animation>` values, with each value being a space-separated list of the following values:

- `<keyframes-name>` or `none`
  - : The name of a [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rules that specifies the animation to apply to an element. The initial value for [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md) is `none`.
- `<animation-duration>`
  - : Determines the length of time that an animation takes to complete one cycle. The value must be one of those available in [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md). The initial value is `0s`.
- `<easing-function>`
  - : Determines the type of transition. The value must be one of those available in [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md). The initial value is `ease`.
- `<animation-delay>`
  - : Determines the amount of time to wait from applying the animation to an element before beginning to perform the animation. The value must be one of those available in [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md). The initial value is `0s`.
- `<single-animation-direction>`
  - : The direction in which the animation is played. The value must be one of those available in [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md). The initial value for [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md) is `normal`.
- `<single-animation-iteration-count>`
  - : The number of times the animation is played. The value must be one of those available in [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md). The initial value for [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md) is `1`.
- `<single-animation-fill-mode>`
  - : Determines how styles should be applied to the animation's target before and after its execution. The value must be one of those available in [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md). The initial value for [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) is `none`.
- `<single-animation-play-state>`
  - : Determines whether the animation is playing or not. The value must be one of those available in [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md). The initial value for [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md) is `running`.
- `<single-animation-timeline>`
  - : Determines the timeline used to control the progress of the animation. The value must be one of those available in [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md). The initial value is `auto`.

## Description

The `animation` property is specified as one or more single animations, separated by commas. Each `animation` within the comma-separated list of animations sets the [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md), [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md), [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md), [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md), [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md), [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md), and [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md). If any of the components are not included in an `animation` declaration, the component value is set to the component's initial value.

> [!NOTE]
> The `animation` shorthand property resets the [animation-range-start](Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md), [animation-range-end](Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md) and [animation-trigger](Web-CSS-Reference-Properties-animation-trigger--6d11e8831d.md) properties to their initial values; `normal`, `normal` and `none`, respectively. These reset-only sub-properties cannot be set in the `animation` shorthand, and including them invalidates the entire declaration. Because the `animation` declaration sets each of these properties to their initial values, they must either be declared after any `animation` shorthand declarations or with greater [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md).

### animation-name

The `<animation-name>` component of each animation is the name for the animation, which may be `none`, a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), or a [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md). The initial value of `animation-name` is `none`, meaning if no `animation-name` value is declared in the `animation` shorthand property, no animation is applied to any of the properties.

The order of other values within an animation definition is important for distinguishing an [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md) value from other values. If a value in the `animation` shorthand can be parsed as a value for an animation property other than `animation-name`, then the value will be applied to that property first and not to `animation-name`. For this reason, the recommended practice is to specify a value for `animation-name` as the last value in a list of values when using the `animation` shorthand; this holds true even when you specify multiple, comma-separated animations using the `animation` shorthand.

### Time values

Each animation can include zero, one, or two occurrences of the [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md) value. The order of time values within each animation definition is important: the first value that can be parsed as a [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md) is assigned to the [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), and the second one is assigned to [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md).

When no `animation-duration` value is specified in the `animation` shorthand property, the duration defaults to `0s`. In this case, the animation will still occur (the [`animationStart`](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationstart_event) and [`animationEnd`](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event) events will be fired), but no animation will be visible to the user.

### animation-timeline

If no `<animation-timeline>` is included in the `animation` shorthand, the shorthand declaration will reset any previously-declared `animation-timeline` values to `auto`, which sets the timeline to the default [documentTimeline](https://developer.mozilla.org/en-US/docs/Web/API/documentTimeline).

If an `<animation-timeline>` value is included, but the user-agent doesn't support `<animation-timeline>` values within the shorthand, the entire `animation` declaration is invalid and ignored. For this reason, when creating [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md), you need to declare the `animation-timeline` property after declaring any `animation` shorthand for it to take effect.

Alternatively, the `<animation-timeline>` can be set within the `animation` shorthand within a CSS [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) block, such as:

```css
@supports (animation: view()) {
  /* CSS for browsers supporting <animation-timeline> within `animation` shorthand */
}
```

### animation-fill-mode and new stacking contexts

In the case of the `animation-fill-mode` [forwards](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) value, animated properties behave as if included in a set [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) property value. If a new stacking context is created during the animation, the target element retains the stacking context after the animation has finished.

## Accessibility

Blinking and flashing animation can be problematic for people with cognitive concerns such as Attention Deficit Hyperactivity Disorder (ADHD). Additionally, certain kinds of motion can be a trigger for vestibular disorders, epilepsy, and migraine and scotopic sensitivity.

Consider providing a mechanism for pausing or disabling animation as well as using the [reduced motion `@media` query](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) to create a complementary experience for users who have expressed a preference for reduced animated experiences.

- [Designing Safer Web Animation For Motion Sensitivity](https://alistapart.com/article/designing-safer-web-animation-for-motion-sensitivity/) via A List Apart (2015)
- [An Introduction to the Reduced Motion Media Query](https://css-tricks.com/introduction-reduced-motion-media-query/) via CSS-Tricks (2017)
- [Responsive Design for Motion](https://webkit.org/blog/7551/responsive-design-for-motion/) via WebKit (2017)
- [Understanding WCAG, Guideline 2.2 — Enough Time: Provide users enough time to read and use content](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [Understanding WCAG Success Criterion 2.2.2: Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide) via W3C (2026)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

## Examples

> [!NOTE]
> Animating [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) properties is discouraged as it leads to layout reflow and repaints. Animating any box model property is inherently CPU-intensive; consider animating the [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property instead.

### Basic usage: a sunrise

In this example, we demonstrate basic usage of the `animation` shorthand by animating a yellow sun across a light blue sky. The sun rises to the center of the viewport and then falls out of sight.

#### HTML

We include a single [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element to represent our sun.

```html
<div class="sun"></div>
```

#### CSS

We start by creating the sun and the sky. The sky is the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) of the HTML document. We hide any content that is outside the viewport, which in our case will be any part of the sun below the horizon, by setting the [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) to hidden. We also use the [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) property to center the sun in the background. We make the sun yellow, declare its [height](Web-CSS-Reference-Properties-height--40f535d07f.md) to be the height of the viewport (`100vh`), and set its width to equal its height by setting the [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) to `1`. We turn the square `<div>` into a circle using the [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) property.

```css
:root {
  overflow: hidden;
  background-color: lightblue;
  display: flex;
  justify-content: center;
}

.sun {
  background-color: yellow;
  border-radius: 50%;
  height: 100vh;
  aspect-ratio: 1;
  animation: 4s linear 0s infinite alternate sunrise;
}
```

Next, we define some animation [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) that will push the element on which they are applied down past the viewport and then return the element to its default position using [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md):

```css
@keyframes sunrise {
  from {
    transform: translateY(110vh);
  }
  to {
    transform: translateY(0);
  }
}
```

The last step is to apply the animation! We use the `animation` shorthand property to apply the `sunrise` keyframe animation to the `.sun` `<div>`. The animation is set to play for infinite iterations, with each one lasting 4 seconds; the animation direction alternates with each iteration:

```css
.sun {
  animation: 4s linear 0s infinite alternate sunrise;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

### Applying multiple animations

This example demonstrates applying multiple animations to a single element. Expanding on the previous example, with a sun that rises and falls on a light blue background, here we will gradually rotate the sun through a rainbow of colors. The timing of the sun's position and color are independent.

```html hidden
<div class="sun"></div>
```

```css hidden
:root {
  overflow: hidden;
  background-color: lightblue;
  display: flex;
  justify-content: center;
}

.sun {
  background-color: yellow;
  border-radius: 50%;
  height: 100vh;
  aspect-ratio: 1 / 1;
}

@keyframes sunrise {
  from {
    transform: translateY(110vh);
  }
  to {
    transform: translateY(0);
  }
}
```

We include the same HTML and CSS as in the previous example, and add a second set of animation `@keyframes` to apply a [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) that rotates the hue through all possible values using the [`hue-rotate()`](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md) filter function:

```css
@keyframes psychedelic {
  from {
    filter: hue-rotate(0deg);
  }
  to {
    filter: hue-rotate(360deg);
  }
}
```

We then apply the two animations to our sun. Multiple animations are separated by commas, and each animation's parameters are set independently:

```css
.sun {
  animation:
    4s linear 0s infinite alternate sunrise,
    24s linear 0s infinite psychedelic;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

### Cascading multiple animations

This example demonstrates what happens when multiple animations define values for the same property. This example expands upon the [basic usage](#basic_usage_a_sunrise) example, with two animations applied that both set a [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) value.

```html hidden
<div class="sun"></div>
```

```css hidden
:root {
  overflow: hidden;
  background-color: lightblue;
  display: flex;
  justify-content: center;
}

.sun {
  background-color: yellow;
  border-radius: 50%;
  height: 100vh;
  aspect-ratio: 1 / 1;
}
```

We use the same HTML and CSS as in the first example, including the original `sunrise` animation, and a second animation named `bounce`. The two animations declare values for the same property:

```css
@keyframes sunrise {
  from {
    transform: translateY(110vh);
  }
  to {
    transform: translateY(0);
  }
}

@keyframes bounce {
  from {
    transform: translateX(-50vw);
  }
  to {
    transform: translateX(50vw);
  }
}
```

We apply both animations to the sun. When two animations apply different values to the same property, animations declared later in the cascade override previously-declared animations. In this case, the `transform` value on the `bounce` animation "wins" the [cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md), and overrides the transform set by `sunrise`, so the sun will only move horizontally.

```css
.sun {
  animation:
    4s linear 0s infinite alternate sunrise,
    4s linear 0s infinite alternate bounce;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

The sun bounces between the
left- and right-hand sides of the viewport. The sun remains in the viewport even
though the `sunrise` animation is defined. The `sunrise` animation's transform property
is overridden by the bounce animation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation)

## See also

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
- JavaScript [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) API
