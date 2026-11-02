---
title: MDN — Keyframe selectors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Keyframe_selectors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2ca98855c3e0b2157df847c5c5ca1546211c834e6242e3fc40af6b5c91c9fc9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1301
---

# MDN — Keyframe selectors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [Understanding timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Keyframe_selectors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/keyframe_selectors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/keyframe_selectors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-selector`
- browser-compat: `css.selectors.keyframe`

## Reference text

CSS **keyframe selectors** identify specific points in an animation timeline where keyframe styles should be applied. These selectors are used exclusively within the [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule.

## Syntax

```css
/* Keywords */
from {
}
to {
}

/* <percentage> values */
0% {
}
50% {
}
100% {
}

/* With <timeline-range-name> */
entry 20% {
}
exit 80% {
}

/* Selector lists */
0%,
50%,
100% {
}
from,
to {
}
```

### Values

- `from`
  - : Represents the start of the animation sequence. It is equivalent to `0%`.
- `to`
  - : Represents the end of the animation sequence. It is equivalent to `100%`.
- `<percentage>`
  - : A [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) between `0%` and `100%`, inclusive, representing the total progression through the animation sequence.
- `<timeline-range-name> <percentage>`
  - : A [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md) preceding a `<percentage>` component represents a specific progress point within the named timeline range.

## Description

A `<keyframe-selector>` can be the `to` or `from` keyword, a percentage between `0%` and `100%`, inclusive, or a comma-separated list of these keywords and/or percentages. When the percentage is preceded by a [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md), it defines a timeline range if the animation timeline is a view progress timeline; otherwise, the selector is ignored. When a comma-separated `<keyframe-selector>` list is used, the style block that follows applies to all the specified progression points.

### Valid percentage values

Percentage values must include the percent sign (`%`). Unitless values (such as `0` and `20`) and values outside the range `0%` to `100%` (such as `-10%` or `110%`) are invalid and will cause the keyframe block to be ignored.

### Cascade, order, precedence, and importance

Property values set by animation `@keyframes` are more important than all normal styles, meaning no matter the [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md), an animated value will override values that do not have an [!important](Web-CSS-Reference-Values-important--6b6df3ee0b.md) flag set. Only important property values and values currently being transitioned take precedence over animated property values.

All keyframe selectors have the same specificity. The order of keyframe selectors within the selector list does not matter. The source order only matters if a duplicate keyframe selector declares a different value for an already declared property on the same selector.

The `!important` flag is not valid within an `@keyframes` definition.

### Omitted start and end selectors

If no `0%` (or `from`) or `100%` (or `to`) keyframe is specified, the browser will use the element's computed styles for those states, allowing the animation to transition smoothly from or to the element's non-animated property values. In other words, if a property is specified in a middle-of-the-timeline keyframe without being set within a starting or ending keyframe selector block, the property will animate from its original value to that value.

For example, if an element has a `red` background color, and the following animation is applied:

```css
@keyframes changeToPurple {
  25%,
  75% {
    background-color: purple;
  }
}
```

The background color will be `red` at the start of the animation, transitioning to `purple` a quarter of the way through the animation, remaining `purple` for half the animation, and transitioning back to `red`, the original background color, starting `75%` of the way through the [animation timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md). See the example that [omits the `to` and `from`](#omitting_to_and_from).

#### Omitted property declarations

When creating an `@keyframes` animation to animate multiple properties, you don't have to declare all the properties in all the keyframe selector blocks.

For example, in the [basic usage](#basic_usage) example, the `opacity` is declared in all the keyframe selector blocks, but only start and end `transform` values are set. In that case, the element will be fully opaque `50%` of the way through the animation timeline, but the point at which the element is transformed `25vw` to the right depends on the [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md) — it will be `50%` in the case of `linear`, but not if `ease-in` is used (which it is in this case).

### Cascade order

If multiple keyframe blocks use the same `<keyframe-selector>`, they [cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md). This means that if the same property is defined in multiple blocks with the same selector, the last declaration in the rule takes precedence. If they define different properties, they are merged.

This animation repeats non-changing values in multiple selector blocks, which is not necessary:

```css
@keyframes uglyAnimation {
  0% {
    transform: translateX(0);
    opacity: 0;
    background-color: purple;
  }
  50% {
    transform: translateX(0);
    opacity: 1;
    background-color: purple;
  }
  75% {
    transform: translateX(0);
    opacity: 0;
    background-color: green;
  }
  100% {
    transform: translateX(50vw);
    opacity: 0;
    background-color: purple;
  }
}
```

We can use the cascade to group values in one selector block, then override them as necessary. The following is equivalent to the previous animation, but with fewer lines of CSS:

```css
@keyframes uglyAnimation {
  0%,
  50%,
  75%,
  100% {
    transform: translateX(0);
    opacity: 0;
    background-color: purple;
  }
  50% {
    opacity: 1;
  }
  75% {
    background-color: green;
  }
  100% {
    transform: translateX(50vw);
  }
}
```

Order is important! We can't ignore the cascade. If we reorder the above incorrectly, we lose the transitions. The following makes the element purple, fully opaque, and resets all the transforms during the entire time the animation is applied. The property values are applied and remain static because the last declaration overrides the declarations made in the previous keyframe selector blocks.

```css
@keyframes makeItPurpleOnly {
  0% {
    background-color: yellow;
  }
  50% {
    opacity: 0;
  }
  75% {
    background-color: green;
  }
  100% {
    transform: translateX(50vw);
  }
  0%,
  50%,
  75%,
  100% {
    transform: translateX(0);
    opacity: 1;
    background-color: purple;
  }
}
```

### With named timeline ranges

Originally defined in the [CSS animation module](Web-CSS-Guides-Animations--e40e6db0ad.md), the [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module expanded the keyframe selector to enable view progress timeline range information to be included directly in the `@keyframes` animation definition. A [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md) can precede the `<percentage>` component of the selector to attach keyframes to specific progress points within the named timeline range. The `<timeline-range-name>` represents the selected predefined named timeline range, and the `<percentage>` after it represents the percentage progress between the start and end of that named timeline range.

```css
@keyframes in-and-out {
  entry 0% {
    opacity: 0;
    transform: translateX(100%);
  }
  entry 100% {
    opacity: 1;
    transform: translateX(0);
  }
  exit 0% {
    opacity: 1;
    transform: translateX(0);
  }
  exit 100% {
    opacity: 0;
    transform: translateX(-100%);
  }
}
```

If the element's animation timeline does not have a corresponding named view timeline range, then any keyframes attached to points on that named timeline range are ignored. These attachment points may be outside the active interval of the animation. When this occurs, the automatic `from` (`0%`) and `to` (`100%`) keyframes are only generated for properties that don't have keyframes at or earlier than `0%` or at or after `100%`, respectively. See the [timeline range name guide](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md) for more information.

## Examples

### Basic usage

This example demonstrates using keywords and percentages by creating a keyframe animation that uses these keyframe selector types.

#### HTML

We include an element that we will animate.

```html
<div>I am animated</div>
```

#### CSS

We provide some basic styling to our box:

```css
div {
  background-color: rebeccapurple;
  color: white;
  width: min-content;
  padding: 10px;
  font: 2rem sans-serif;
}
```

We create an [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) animation, applying styles to the `from` and `to` keywords and a middle percentage. We animate the [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) and the [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) properties.

```css
@keyframes slide-and-fade {
  from {
    transform: translateX(0);
    opacity: 0;
  }
  50% {
    opacity: 1;
  }
  to {
    transform: translateX(50vw);
    opacity: 0;
  }
}
```

We apply our animation to the element using the [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand property:

```css
div {
  animation: slide-and-fade 4s ease-in infinite;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Keyframe_selectors)

### Selector lists

Using the same HTML and basic styling as in the previous example, this example demonstrates the use of comma-separated selectors to group keyframes, applying the same styles at multiple points in an animation.

```html hidden
<div>I am animated</div>
```

#### CSS

We create a `pulse` animation that changes the size of our element.

```css
div {
  animation: pulse 4s linear infinite;
}

@keyframes pulse {
  0%,
  75% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.2);
  }
  25%,
  100% {
    transform: scale(0.8);
  }
}
```

```css hidden
div {
  background-color: rebeccapurple;
  color: white;
  width: min-content;
  padding: 10px;
  font: 2rem sans-serif;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Keyframe_selectors)

By using a selector list with multiple comma-separated keyframe selectors, the animation "pauses" from the `25%` keyframe until it reaches the `75%` keyframe.

### Omitting `to` and `from`

This example demonstrates how, when the `to` or `from` keyframe selectors are not included in a `@keyframes` animation definition, the animated properties will animate to and from the original, non-animated property values.

#### HTML

We include a few elements. We will be animating all of them.

```html
<div>I am animated</div>
<div>I am animated</div>
<div>I am animated</div>
```

#### CSS

We provide basic styles to our elements, and give each one a different [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width) and [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md). We will animate these two properties.

```css
div {
  background-color: magenta;
  outline: 10px dashed black;
  color: white;
  width: min-content;
  padding: 10px;
  font: 2rem sans-serif;
  margin: 35px auto;

  animation: changes 5s linear infinite;
}
div:first-of-type {
  background-color: blue;
  outline-width: 0;
}
div:last-of-type {
  background-color: green;
  outline-width: 20px;
}
```

We create an animation that sets an element's `background-color` and `outline-width` at `30%` and `40%` keyframes.

```css
@keyframes changes {
  30%, 40% {
    background-color: black;
    outline-width: 15px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Keyframe_selectors)

The `background-color` and `outline-width` properties are set in `30%` and `40%` keyframes. As a result, the elements' `background-color` values animate from `green`, `magenta`, and `blue` to `black` while their `outline-width` values animate from `0px`, `10px`, and `20px` to `15px`. They remain in that state for one-tenth of the animation — between `30%` and `40%` duration. After `40%` duration, these properties animate back to their initial values again.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Keyframe_selectors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Keyframe_selectors)

## See also

- [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)
- [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md)
- [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md)
- [Understanding timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md)
- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
