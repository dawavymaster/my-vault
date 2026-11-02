---
title: MDN — `animation-play-state` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a39c8eb7e48c2f9b4225cb00a78c8e4bb396fabb72894e28a23b353c8dbb4ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — `animation-play-state` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-composition` CSS property](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md) · [`animation-delay` CSS property](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-play-state/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-play-state/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.animation-play-state`

## Reference text

The **`animation-play-state`** [CSS](Web-CSS--2f6ea8623d.md) property sets whether an animation is running or paused.

Resuming a paused animation will start the animation from where it left off at the time it was paused, rather than starting over from the beginning of the animation sequence.

[MDN InteractiveExample — CSS Demo: animation-play-state](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state)

```css interactive-example-choice
animation-play-state: paused;
```

```css interactive-example-choice
animation-play-state: running;
```

```html interactive-example
<section class="flex-column" id="default-example">
  <div class="animating" id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  background-color: #1766aa;
  color: white;
  margin: auto;
  margin-left: 0;
  border: 5px solid #333333;
  width: 150px;
  height: 150px;
  border-radius: 50%;
}

.animating {
  animation-name: slide;
  animation-duration: 3s;
  animation-timing-function: ease-in;
  animation-iteration-count: infinite;
  animation-direction: alternate;
}

@keyframes slide {
  from {
    background-color: orange;
    color: black;
    margin-left: 0;
  }
  to {
    background-color: orange;
    color: black;
    margin-left: 80%;
  }
}
```

## Syntax

```css
/* Single animation */
animation-play-state: running;
animation-play-state: paused;

/* Multiple animations */
animation-play-state: paused, running, running;

/* Global values */
animation-play-state: inherit;
animation-play-state: initial;
animation-play-state: revert;
animation-play-state: revert-layer;
animation-play-state: unset;
```

### Values

This property is specified as a comma-separated list of the following keyword values:

- `running`
  - : The **animation** is currently **playing**.
- `paused`
  - : The **animation** is currently **paused**.

> [!NOTE]
> When you specify multiple comma-separated values on an `animation-*` property, they are applied to the animations in the order in which the [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)s appear. For situations where the number of animations and `animation-*` property values do not match, see [Setting multiple animation property values](Web-CSS-Guides-Animations-Using--529aa3a3f6.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state)

## Examples

### Pausing an animation

This animation is paused, but runs when you hover over it.

#### HTML

```html
<div class="box"></div>
```

#### CSS

```css
.box {
  background-color: rebeccapurple;
  border-radius: 10px;
  width: 100px;
  height: 100px;
  animation-name: rotate;
  animation-duration: 0.7s;
  animation-iteration-count: infinite;
  animation-play-state: paused;
}

.box:hover {
  animation-play-state: running;
}

@keyframes rotate {
  0% {
    transform: rotate(0);
  }
  100% {
    transform: rotate(360deg);
  }
}
```

#### Result

Hover over the rectangle to play the animation.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state)

See [CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-play-state)

## See also

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- JavaScript [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) API
- Other related animation properties: [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md), [animation-composition](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md), [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md), [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md), [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md), [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md), [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md), [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)
